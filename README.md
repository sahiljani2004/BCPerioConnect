# BCPerioConnect — Django Clinic Management Portal

A starter Django project for a periodontal/dental clinic portal. It includes the project configuration, eight Django apps, a reusable base template, static/media handling, starter data models, forms, URL routes, and a responsive landing page.

## 1. Requirements
- Python 3.10+
- pip

## 2. Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py makemigrations accounts treatments appointments patient_records referrals staff
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

## 3. Apps
- `core`: public pages and home page
- `accounts`: custom user model and patient/dentist/staff/admin roles
- `treatments`: clinic treatment catalogue
- `appointments`: appointment booking records
- `patient_records`: patient clinical record shell
- `referrals`: dentist-to-clinic referrals
- `staff`: staff profile records
- `administration`: administration dashboard

## 4. Initial clinic configuration
The landing page currently uses placeholder clinic information:
- Clinic: BC PerioConnect Dental & Periodontal Clinic
- Description: Periodontal and dental care coordination portal
- Contact details: replace placeholders in `templates/core/home.html`

Update the clinic name, contact details, privacy notice, and workflows before production use.

## 5. Roles
The custom user model supports `PATIENT`, `DENTIST`, `STAFF`, and `ADMIN`. New users default to `PATIENT`. Create administrator accounts with `createsuperuser`; assign other roles through Django Admin.

## 6. Static and media files
- Project static assets: `static/`
- Uploaded files: `media/`
- In development, Django serves these through `static()` URL helpers.
- For production, configure a proper web server/object storage and set `DEBUG=False`.

## 7. Manual test checklist
- [ ] Home page opens at `/`
- [ ] `/admin/` opens and superuser can sign in
- [ ] User can be created and assigned a role in admin
- [ ] Treatment records can be added in admin
- [ ] Appointment, patient record, referral, and staff models appear in admin
- [ ] Invalid required form fields are rejected by Django validation
- [ ] Patient-only and staff-only views enforce role checks when implemented
- [ ] Check the home page at desktop and mobile widths
- [ ] Confirm uploaded media is stored under `media/`

This is a project foundation, not a production-ready electronic health record. Add authentication flows, consent, audit logging, access policies, backups, encryption, and applicable privacy/compliance controls before storing real patient information.

## 8. GitHub
```bash
git init
git add .
git status
git commit -m "Create BCPerioConnect Django project foundation"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/BCPerioConnect.git
git push -u origin main
```
Before pushing, check `git status` and confirm `.env`, database files, and `media/` are not tracked. Never commit real patient data or production secrets.


## Week 2 — Public website
See `docs/WEEK2_PUBLIC_WEBSITE.md` for the public pages added, clinic approval items and manual test checklist. Public page copy contains placeholders because clinic-approved details and images were not included in the supplied archive.
