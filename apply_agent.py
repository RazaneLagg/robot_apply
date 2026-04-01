import json
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from pathlib import Path


class UserProfile:
    
    def __init__(self, profile_path):
        self.data = self.load_profile(profile_path)
    
    def load_profile(self, profile_path):
        try:
            with open(profile_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Profil non trouvé: {profile_path}. Vérifiez que le fichier existe.")
    
    def get_application_data(self):
        personal = self.data['personal_info']
        docs = self.data['documents']
        
        return {
            "first_name": personal['first_name'],
            "last_name": personal['last_name'],
            "email": personal['email'],
            "phone": personal.get('phone', ''),
            "cv_path": docs['cv_path'],
            "message": self.generate_motivation_message()
        }
    
    def generate_motivation_message(self):
        experience = self.data['experience']
        motivation = self.data['motivation']
        
        if motivation['auto_generate']:
            message = f"Avec {experience['years']} ans d'expérience en {experience['domain']}, "
            message += f"je suis motivée pour mettre mes compétences ({', '.join(experience['skills'][:2])}) "
            message += "au service de votre entreprise. "
            message += motivation['default_message']
            return message
        else:
            return motivation['default_message']


class ApplicationAgent:
    
    def __init__(self, user_profile, headless=False):
        self.profile = user_profile
        self.driver = None
        self.headless = headless
        self.application_history = []
    
    def debug_form_fields(self):
        try:
            all_inputs = self.driver.find_elements(By.TAG_NAME, "input")
            print("\n[DEBUG] Champs détectés:")
            for inp in all_inputs:
                field_type = inp.get_attribute('type') or 'text'
                field_name = inp.get_attribute('name') or 'sans-nom'
                field_id = inp.get_attribute('id') or 'sans-id'
                field_placeholder = inp.get_attribute('placeholder') or ''
                print(f"  - Type: {field_type}, Name: {field_name}, ID: {field_id}, Placeholder: {field_placeholder}")
            print()
        except Exception as e:
            print(f"[DEBUG] Erreur: {e}")
    
    def setup_browser(self):
        chrome_options = Options()
        
        if self.headless:
            chrome_options.add_argument("--headless")
        
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("[AGENT] Navigateur initialisé")
    
    def apply_to_job(self, job_url, auto_submit=False):
        if not self.driver:
            self.setup_browser()
        
        print(f"\n[AGENT] Nouvelle candidature")
        print(f"[AGENT] URL: {job_url}")
        
        app_data = self.profile.get_application_data()
        
        start_time = time.time()
        
        try:
            print("[1/5] Chargement de l'offre...")
            self.driver.get(job_url)
            time.sleep(2)
            
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)
            
            wait = WebDriverWait(self.driver, 10)
            
            print("[2/5] Remplissage du formulaire...")
            
            prenom_field = wait.until(EC.presence_of_element_located((By.NAME, "prenom")))
            prenom_field.clear()
            prenom_field.send_keys(app_data['first_name'])
            time.sleep(0.3)
            
            nom_field = self.driver.find_element(By.NAME, "nom")
            nom_field.clear()
            nom_field.send_keys(app_data['last_name'])
            time.sleep(0.3)
            
            email_field = self.driver.find_element(By.NAME, "email")
            email_field.clear()
            email_field.send_keys(app_data['email'])
            time.sleep(0.3)
            
            if app_data['phone']:
                phone_filled = False
                phone_selectors = [
                    (By.NAME, "telephone"),
                    (By.NAME, "phone"),
                    (By.ID, "telephone"),
                    (By.ID, "phone"),
                    (By.CSS_SELECTOR, "input[type='tel']"),
                    (By.XPATH, "//input[contains(@name, 'tel')]"),
                    (By.XPATH, "//input[contains(@placeholder, 'téléphone')]"),
                    (By.XPATH, "//input[contains(@placeholder, 'Téléphone')]"),
                ]
                
                for selector_type, selector_value in phone_selectors:
                    try:
                        phone_field = self.driver.find_element(selector_type, selector_value)
                        phone_field.clear()
                        phone_field.send_keys(app_data['phone'])
                        time.sleep(0.3)
                        phone_filled = True
                        print(f"[AGENT] Téléphone rempli {selector_type}")
                        break
                    except:
                        continue
                
                if not phone_filled:
                    print("[WARN] Champ téléphone non trouvé")
            
            print("[3/5] Upload CV...")
            cv_input = self.driver.find_element(By.CSS_SELECTOR, "input[type='file'][name*='cv']")
            cv_input.send_keys(str(Path(app_data['cv_path']).resolve()))
            time.sleep(2)
            print(f"[AGENT] CV uploadé")
            
            print("[4/5] Message de motivation...")
            if app_data['message']:
                try:
                    message_field = self.driver.find_element(By.NAME, "message")
                    message_field.clear()
                    message_field.send_keys(app_data['message'])
                    time.sleep(0.5)
                    print("[AGENT] Message inséré")
                except:
                    pass
            
            print("[5/5] Acceptation RGPD...")
            try:
                rgpd_checkbox = self.driver.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
                if not rgpd_checkbox.is_selected():
                    self.driver.execute_script("arguments[0].click();", rgpd_checkbox)
                    time.sleep(0.5)
            except:
                pass
            
            duration = time.time() - start_time
            
            if auto_submit:
                submit_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
                submit_button.click()
                print(f"[AGENT] Candidature envoyée automatiquement en {duration:.1f}s")
                self.save_application_record(job_url, "success", duration)
                time.sleep(3)
                return True
            else:
                print("\n" + "="*70)
                print("AGENT PRÊT, CANDIDATURE COMPLÉTÉE")
                print("="*70)
                print(f"\nL'agent a rempli le formulaire en {duration:.1f}s")
                print("L'agent attend votre validation")
                print("\nAppuyez sur ENTRÉE pour fermer")
                input()
                self.save_application_record(job_url, "pending_validation", duration)
                time.sleep(30)
                return True
            
        except Exception as e:
            print(f"\n[AGENT ERROR] {str(e)}")
            self.save_application_record(job_url, "failed", time.time() - start_time, str(e))
            time.sleep(30)
            return False
        
        finally:
            if self.driver:
                self.driver.quit()
                print("[AGENT] Session terminée")
    
    def save_application_record(self, job_url, status, duration, error=None):
        record = {
            "timestamp": datetime.now().isoformat(),
            "job_url": job_url,
            "status": status,
            "duration_seconds": round(duration, 2),
            "profile_used": self.profile.data['personal_info']['email']
        }
        
        if error:
            record["error"] = error
        
        self.application_history.append(record)
    
    def get_application_stats(self):
        total = len(self.application_history)
        success = len([r for r in self.application_history if r['status'] == 'success'])
        pending = len([r for r in self.application_history if r['status'] == 'pending_validation'])
        failed = len([r for r in self.application_history if r['status'] == 'failed'])
        
        return {
            "total_applications": total,
            "successful": success,
            "pending": pending,
            "failed": failed,
            "success_rate": (success / total * 100) if total > 0 else 0
        }
    
    def save_history(self, filepath="application_history.json"):
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({
                "applications": self.application_history,
                "stats": self.get_application_stats()
            }, f, indent=2, ensure_ascii=False)
        print(f"[AGENT] Historique sauvegardé: {filepath}")


def demo_wapply_style():
    print("="*70)
    print("AGENT D'APPLICATION AUTOMATIQUE")
    print("="*70)
    print("\nFonctionnement:")
    print("1. Votre profil est stocké")
    print("2. L'agent remplit automatiquement les formulaires")
    print("="*70)
    
    profile = UserProfile(profile_path="user_profile.json")
    
    print("\n[PROFIL] Informations:")
    print(f"  Nom: {profile.data['personal_info']['first_name']} {profile.data['personal_info']['last_name']}")
    print(f"  Email: {profile.data['personal_info']['email']}")
    print(f"  Expérience: {profile.data['experience']['years']} ans en {profile.data['experience']['domain']}")
    print(f"  Compétences: {', '.join(profile.data['experience']['skills'])}")
    
    agent = ApplicationAgent(user_profile=profile, headless=False)
    
    job_url = "https://sigplc.nous-recrutons.fr/poste/w631b6phha-vendeur-comptoir-hf-negoce-materiaux/"
    
    print(f"\n[AGENT] Cible: {job_url}")
    print("\n" + "="*70)
    input("Appuyez sur ENTRÉE pour lancer l'agent automatique...")
    print("="*70 + "\n")
    
    success = agent.apply_to_job(job_url, auto_submit=False)
    
    stats = agent.get_application_stats()
    print("\n" + "="*70)
    print("STATISTIQUES DE L'AGENT")
    print("="*70)
    print(f"Total de candidatures: {stats['total_applications']}")
    print(f"Réussies: {stats['successful']}")
    print(f"En attente: {stats['pending']}")
    print(f"Échouées: {stats['failed']}")
    print(f"Taux de succès: {stats['success_rate']:.1f}%")
    print("="*70)
    
    agent.save_history()
    
    return success


if __name__ == "__main__":
    demo_wapply_style()