# Amar Fabricators & Engineers — Phase 2 Website & Custom CMS

A complete Phase 2 redesign and modernization for **Amar Fabricators & Engineers (Est. 1984, ISO 9001:2015)** built with Django 4.2, SQLite, and a custom staff CMS portal.

---

## Key Features

### Public Website
- **Official Brand Identity:** Uses the registered **AFE Gear + Tricolor mark** (favicon & shutter preloader) and **AMAR Fabricators & Engineers** wordmark, paired with a modern **Midnight Slate + Industrial Cerulean** theme (`Manrope` & `Inter`).
- **Home Page (`/`):** 3-second bottom-to-top **shutter-lift preloader** (home only), editorial split hero, GPU-smooth capabilities ticker, dynamic Capabilities grid, KPI metrics, Machine Park snapshot, clickable Industries grid, 6-step workflow, Engineering Tools promo band, Featured Projects, OEM Partners strip, Insights/Blog, and Newsletter signup.
- **Smooth Cross-Page Navigation:** Native CSS View Transitions API (`@view-transition`) + hairline top progress indicator + lag-free scroll reveal.
- **Manufacturing Capabilities (`/capabilities/` & `/capabilities/<slug>/`):** Filterable processes with technical specs, materials, standards, related machines, and RFQ CTA.
- **Machinery & Shopfloor Inventory (`/machinery/`):** Filterable equipment table (CNC Turning, VMC, 10-Axis Robotic TIG, 1000T Hydraulic Press, Portable CMM, etc.).
- **Projects & Case Studies (`/projects/` & `/projects/<slug>/`):** Filterable by industry sector with dedicated case-study detail pages.
- **Interactive Metal Weight Calculator (`/tools/weight-calculator/`):** Live calculator for plates, round bars, pipes, and square bars with direct pre-filled RFQ handoff.
- **Materials & Finishes Guide (`/materials/`):** Filterable alloy & coating matrix (`IS 2062`, `A516`, `SS 304/316L`, `EN8/EN24`, `Alu 5083/6061`, `C5-M Epoxy`, Passivation).
- **NDT & Testing Center (`/ndt-testing/`):** RT/UT/MT/PT/VT/CMM/DFT inspection matrix and sample ITP Hold/Witness points.
- **Technical Downloads (`/downloads/`):** Filterable OEM resource library (ISO certificate, brochures, tolerances, WPS summaries).
- **Additional Pages:** About (`/about/`), Quality & Compliance (`/quality/`), 6-Step Process (`/process/`), Clients & Global Reach (`/clients/`), Insights/Blog (`/blog/`), Technical FAQ (`/faq/`), Careers (`/career/` + `/career/apply/<id>/`), Vendor Registration (`/vendor-registration/`), and Contact / RFQ with Drawing Upload, Batch Type & Mutual NDA option (`/contact/`).

### Custom CMS Portal (`/cms/`)
Access directly by URL at **`/cms/`** (hidden from public navigation):
- **Default Demo Credentials:**
  - **Username:** `admin`
  - **Password:** `Admin@Amar`
- **Dashboard:** Live KPI counters, unread lead badges, **RFQ Lead Pipeline** bar, recent submissions.
- **Site Settings & KPIs:** Edit company details, email, phone, address, map embed, hero text, and KPI counters live.
- **Full CRUD + Search:** Capabilities, Machinery Park, Projects, Industries, Materials Guide, Technical Downloads, Clients & OEMs, Supply Regions, Blog/Insights, FAQs, and Job Openings.
- **Lead Inbox + CSV Exports:** RFQs/Inquiries (status workflow + drawing downloads + CSV export), Job Applications (CV downloads + status updates), Vendor Registrations (GST/Udyam/Brochure downloads), and Newsletter Subscribers (CSV export).
- **My Account (`/cms/account/`):** Update profile & change password.

---

## Quick Setup at Home (Windows)

### Option 1: One-Click Script (Recommended)
1. Clone this branch:
   ```powershell
   git clone -b phase-2 https://github.com/chpatel1304/Amar_fabricators.git
   cd Amar_fabricators
   ```
2. Double-click **`start_local.bat`** (or run `.\start_local.bat` in PowerShell).
   - It automatically creates a virtual environment (`venv`), installs `requirements.txt`, applies migrations, **seeds all Phase 2 dummy data + `admin / Admin@Amar`**, and starts the server at `http://127.0.0.1:8000/`.

### Option 2: Manual Setup
```powershell
git clone -b phase-2 https://github.com/chpatel1304/Amar_fabricators.git
cd Amar_fabricators
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_phase2
python manage.py runserver 127.0.0.1:8000
```

> **Note:** Both the pre-seeded `db.sqlite3` AND the idempotent management command `python manage.py seed_phase2` are included in the repository. Even if you delete `db.sqlite3`, running `migrate` + `seed_phase2` recreates all sample capabilities, machinery, projects, materials, downloads, blog posts, FAQs, jobs, sample inquiries, and the CMS admin account automatically.
>
> **Important:** Change the default CMS password, Django `SECRET_KEY`, and SMTP credentials via environment variables before deploying to production.
