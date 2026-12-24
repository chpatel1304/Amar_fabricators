from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from myapp.models import (
    SiteSetting,
    Capability,
    Machine,
    Industry,
    Project,
    ClientPartner,
    SupplyRegion,
    BlogPost,
    FAQ,
    JobOpening,
    Contact,
    VendorRegistration,
    NewsletterSubscriber,
    MaterialGrade,
    TechnicalDownload,
)


class Command(BaseCommand):
    help = "Seed realistic Phase 2 demo data for Amar Fabricators & Engineers"

    def handle(self, *args, **options):
        # 1. Default CMS Admin User
        admin_user, created = User.objects.get_or_create(
            username="admin",
            defaults={"email": "admin@amarfabricators.local", "is_staff": True, "is_superuser": True},
        )
        if created:
            admin_user.set_password("Admin@Amar")
            admin_user.save()
            self.stdout.write(self.style.SUCCESS("Created CMS admin user: admin / Admin@Amar"))
        else:
            admin_user.is_staff = True
            admin_user.is_superuser = True
            admin_user.set_password("Admin@Amar")
            admin_user.save()

        # 2. Site Settings
        SiteSetting.get_solo()

        # 3. Capabilities
        caps = [
            {
                "title": "CNC Turning Centers",
                "slug": "cnc-turning",
                "category": "Machining",
                "spec_badge": "UP TO Ø 1000 MM",
                "short_summary": "Heavy-duty CNC turning for precision flanges, shafts, housings, and large rotational assemblies up to 1 meter diameter.",
                "description": "Our state-of-the-art CNC turning centers deliver tight-tolerance cylindrical components tailored to customer drawings.\n\nWe handle medium-to-heavy alloy steels, stainless steel (304/316L), and cast/forged rings with consistent surface finish and full CMM traceability.",
                "materials": "Carbon Steel, EN8/EN24, SS 304/316L, Aluminium",
                "standards": "ISO 9001:2015, ISO 2768-mK",
                "image_path": "images/manu-cap-1.jpg",
                "sort_order": 1,
            },
            {
                "title": "CNC Vertical Milling Centers",
                "slug": "cnc-vmc-machining",
                "category": "Machining",
                "spec_badge": "2600 × 1500 × 800 MM",
                "short_summary": "Large-envelope CNC VMC machining for welded frames, baseplates, telecom mounts, and precision EV battery housings.",
                "description": "Equipped with heavy-duty vertical machining centers capable of handling components up to 2600 mm × 1500 mm × 800 mm.\n\nPost-weld machining ensures flatness, parallelism, and bore alignment across large fabricated assemblies.",
                "materials": "IS 2062 E250/E350, SS 304/316, Aluminium 6061/5083",
                "standards": "ISO 9001:2015, ASME Y14.5 GD&T",
                "image_path": "images/manu-cap-3.png",
                "sort_order": 2,
            },
            {
                "title": "10-Axis Robotic TIG Welding",
                "slug": "robotic-tig-welding",
                "category": "Joining",
                "spec_badge": "10-AXIS ROBOTIC CELL",
                "short_summary": "Automated continuous GTAW/TIG robotic welding delivering repeatable penetration, zero-spatter aesthetics, and higher throughput.",
                "description": "Our 10-Axis TIG Welding Robotic Cell enables high-volume, uninterrupted precision welding for critical stainless steel and aluminum assemblies.\n\nAutomated seam tracking drastically reduces cycle times and distortion while maintaining radiographic-grade weld integrity.",
                "materials": "SS 304/316L, Aluminium Alloys, Carbon Steel",
                "standards": "ASME Section IX, EN 9606, Approved WPS/PQR",
                "image_path": "images/manu-cap-5.jpg",
                "sort_order": 3,
            },
            {
                "title": "MIG / GMAW Heavy Fabrication",
                "slug": "mig-heavy-fabrication",
                "category": "Joining",
                "spec_badge": "ASME / EN QUALIFIED",
                "short_summary": "Structural and precision sheet-to-heavy-plate fabrication using qualified GMAW, GTAW, and SMAW welding procedures.",
                "description": "From structural skids and renewable energy frames to oil & gas pressure housings, our ASME and EN qualified welders fabricate complex geometries with minimal distortion.\n\nEvery batch is backed by EN 10204 3.1 Mill Test Certificates and optional Dye Penetrant / Ultrasonic NDT.",
                "materials": "Carbon Steel, Boiler Quality Steel, SS 304/316, Aluminium",
                "standards": "ASME Sec IX, AWS D1.1, EN 1090",
                "image_path": "images/manu-cap-7.jpg",
                "sort_order": 4,
            },
            {
                "title": "1000-Ton Hydraulic Press Forming",
                "slug": "hydraulic-press-forming",
                "category": "Forming",
                "spec_badge": "UP TO 1000 TONS",
                "short_summary": "Deep drawing, heavy plate bending, and precision metal forming for industrial enclosures, dished ends, and structural profiles.",
                "description": "Our 1000-ton hydraulic press provides controlled high-pressure forming across thick steel and aluminum plates.\n\nIdeal for repeat OEM brackets, chassis ribs, wind-energy flanges, and heavy machinery covers.",
                "materials": "MS, IS 2062, SS 304/316, High-Tensile Steel",
                "standards": "ISO 9001:2015, Customer Tooling Specs",
                "image_path": "images/manu-cap-2.jpg",
                "sort_order": 5,
            },
            {
                "title": "Corrosion Coating & Portable CMM",
                "slug": "painting-portable-cmm",
                "category": "Quality",
                "spec_badge": "CMM Ø 2400 MM",
                "short_summary": "Industrial anti-corrosion epoxy/PU painting paired with laser-accurate Portable CMM inspection up to 2400 mm diameter.",
                "description": "Surface preparation and multi-coat corrosion-resistant painting follow strict DFT (Dry Film Thickness) and customer painting specifications.\n\nFinal dimensional verification is executed with our Portable Coordinate Measuring Machine (CMM) covering up to 2400 mm diameter, producing export-ready digital inspection reports.",
                "materials": "Epoxy Primer, PU Topcoat, Zinc-Rich Systems",
                "standards": "ISO 12944, ISO 9001:2015, Digital CMM Reports",
                "image_path": "images/manu-cap-13.jpg",
                "sort_order": 6,
            },
        ]
        for c in caps:
            Capability.objects.update_or_create(slug=c["slug"], defaults=c)

        # 4. Machinery Inventory
        machines = [
            ("Heavy-Duty CNC Turning Center", "Machining", "Ø 1000 mm × 1500 mm", "±0.015 mm", 2, "Operational", "Large flanges & shafts", 1),
            ("Large CNC Vertical Milling Center (VMC)", "Machining", "2600 × 1500 × 800 mm", "±0.02 mm", 2, "Operational", "Post-weld frame machining", 2),
            ("10-Axis Robotic TIG Welding Cell", "Welding", "Multi-axis Rotary Table", "±0.05 mm path", 1, "Commissioning", "High-throughput SS/Alu", 3),
            ("Pulsed MIG / GMAW Welding Stations", "Welding", "400A – 500A Synergic", "ASME WPS", 8, "Operational", "Third-party qualified welders", 4),
            ("Heavy Hydraulic Press", "Forming", "Up to 1000 Tons Force", "±0.2 mm", 1, "Operational", "Deep drawing & heavy bends", 5),
            ("Industrial Spray & Epoxy Paint Booth", "Finishing", "6000 × 4000 × 3500 mm", "DFT Verified", 1, "Operational", "Corrosion-resistant systems", 6),
            ("Portable CMM Arm (3D Laser)", "Quality", "Up to Ø 2400 mm Range", "±0.025 mm", 1, "Operational", "Export GD&T dossiers", 7),
            ("Surface Blast & NDT Inspection Bay", "Quality", "Up to 5 Ton Crane Lift", "Sa 2.5", 1, "Operational", "DP / Ultrasonic coordination", 8),
        ]
        for name, dept, cap, tol, qty, status, notes, order in machines:
            Machine.objects.update_or_create(
                name=name,
                defaults={
                    "department": dept, "capacity_spec": cap, "accuracy_tolerance": tol,
                    "quantity": qty, "status": status, "notes": notes, "sort_order": order,
                },
            )

        # 5. Industries
        industries_data = [
            ("Telecom Industry", "telecom", "Precision tower brackets, RF enclosures, and machined mounting frames.", "images/tele.jpg", 1),
            ("Renewable Energy", "renewable-energy", "Solar tracker assemblies, wind turbine fixtures, and corrosion-coated frames.", "images/home-2.jpg", 2),
            ("EV Industry", "ev-industry", "Lightweight aluminum battery trays, chassis mounts, and robotic-welded subframes.", "images/ev.jpg", 3),
            ("Oil & Gas", "oil-and-gas", "Heavy skids, ASME-welded flanges, manifolds, and offshore coated assemblies.", "images/og.jpg", 4),
            ("Heavy Machinery", "heavy-machinery", "Large VMC-machined baseplates, bearing housings, and custom gear covers.", "images/home-3.jpg", 5),
            ("Export OEMs", "export-oems", "CMM-verified, seaworthy-packed fabricated assemblies shipped globally.", "images/carousel-1.jpg", 6),
        ]
        ind_map = {}
        for name, slug, tagline, img, order in industries_data:
            obj, _ = Industry.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "tagline": tagline, "image_path": img, "sort_order": order},
            )
            ind_map[slug] = obj

        # 6. Projects / Case Studies
        projects_data = [
            {
                "title": "Aluminum EV Battery Enclosure Subframe",
                "slug": "ev-battery-enclosure-subframe",
                "industry": ind_map["ev-industry"],
                "client_sector": "Commercial EV OEM",
                "location": "Pune, Maharashtra",
                "year": "2025",
                "material": "Aluminium 5083 / 6061-T6",
                "weight_tonnage": "185 kg / Unit",
                "processes_used": "Robotic TIG, CNC VMC, Portable CMM",
                "summary": "Precision-welded and VMC-machined battery pack support frame meeting IP67 flatness tolerances.",
                "details": "Executed end-to-end from certified aluminum extrusion cutting through robotic TIG welding and final datum machining on our 2600mm VMC.\n\n100% of units passed Portable CMM flatness checks under ±0.15 mm across the sealing flange.",
                "image_path": "images/ev.jpg",
                "sort_order": 1,
            },
            {
                "title": "Offshore Skid Baseplate & Pipe Supports",
                "slug": "offshore-skid-baseplate",
                "industry": ind_map["oil-and-gas"],
                "client_sector": "Oil & Gas EPC Contractor",
                "location": "Jamnagar, Gujarat",
                "year": "2025",
                "material": "IS 2062 E350 / SS 316L",
                "weight_tonnage": "6.8 Tons",
                "processes_used": "Heavy GMAW, CNC Machining, Epoxy Coating",
                "summary": "Heavy structural pump skid fabricated per AWS D1.1 with C5-M marine corrosion-resistant coating.",
                "details": "Welded by ASME/EN third-party qualified welders with full radiographic and dye-penetrant NDT clearance.\n\nMachined mounting pads ensure pump-motor alignment within ±0.05 mm.",
                "image_path": "images/og.jpg",
                "sort_order": 2,
            },
            {
                "title": "5G Telecom Tower Mounting Assemblies",
                "slug": "telecom-tower-mounting-assemblies",
                "industry": ind_map["telecom"],
                "client_sector": "Telecom Infra OEM",
                "location": "Ahmedabad, Gujarat",
                "year": "2024",
                "material": "Galvanized Carbon Steel",
                "weight_tonnage": "24 Tons Batch",
                "processes_used": "1000T Hydraulic Press, MIG Welding, Coating",
                "summary": "High-volume heavy-formed mounting brackets engineered for high wind-load telecom towers.",
                "details": "Produced repeatable formed profiles on our 1000-ton hydraulic press followed by fixture-guided MIG welding for rapid interchangeability during field installation.",
                "image_path": "images/tele.jpg",
                "sort_order": 3,
            },
            {
                "title": "Solar Tracker Torque Tube Flanges",
                "slug": "solar-tracker-torque-flanges",
                "industry": ind_map["renewable-energy"],
                "client_sector": "Utility Solar OEM",
                "location": "Kutch, Gujarat",
                "year": "2025",
                "material": "EN8 / Carbon Steel",
                "weight_tonnage": "12.5 Tons",
                "processes_used": "CNC Turning, Drilling, Anti-Corrosion Paint",
                "summary": "Large-diameter CNC turned hub flanges supplied in repeat monthly schedules for solar farms.",
                "details": "Turned up to Ø 850 mm with concentricity strictly controlled for smooth multi-decade tracker rotation in harsh desert environments.",
                "image_path": "images/manu-cap-1.jpg",
                "sort_order": 4,
            },
            {
                "title": "Heavy Gearbox Bearing Housing",
                "slug": "heavy-gearbox-bearing-housing",
                "industry": ind_map["heavy-machinery"],
                "client_sector": "Industrial Machinery OEM",
                "location": "Vadodara, Gujarat",
                "year": "2024",
                "material": "IS 2062 E250 Welded Housing",
                "weight_tonnage": "3.4 Tons",
                "processes_used": "Fabrication, Stress Relief, CNC VMC, CMM",
                "summary": "Fabricated and precision-bored twin-shaft gearbox housing inspected via Portable CMM.",
                "details": "Full weld traceability followed by post-weld stress relieving and single-setup precision boring on our large-envelope CNC VMC.",
                "image_path": "images/manu-cap-4.jpg",
                "sort_order": 5,
            },
            {
                "title": "Export Stainless Process Frame",
                "slug": "export-stainless-process-frame",
                "industry": ind_map["export-oems"],
                "client_sector": "European Automation OEM",
                "location": "Stuttgart, Germany (Export)",
                "year": "2025",
                "material": "SS 316L Pickled & Passivated",
                "weight_tonnage": "2.1 Tons",
                "processes_used": "GTAW TIG Welding, CMM Report, Seaworthy Crating",
                "summary": "Zero-spatter stainless steel modular machine chassis exported with full EN 10204 3.1 dossier.",
                "details": "Packed in fumigated ISPM-15 export crates with VCI moisture barrier and complete digital Portable CMM dimensional certificate.",
                "image_path": "images/manu-cap-11.jpg",
                "sort_order": 6,
            },
        ]
        for p in projects_data:
            Project.objects.update_or_create(slug=p["slug"], defaults=p)

        # 7. Clients (Sample demo OEM partners)
        clients = [
            ("Apex Telecom Infra", "Telecom"),
            ("SolarGrid Energy", "Renewables"),
            ("VoltMotion Mobility", "EV Industry"),
            ("Indus PetroTech", "Oil & Gas"),
            ("Vortex Heavy Drives", "Machinery"),
            ("EuroMech Systems", "Export OEM"),
            ("NovaWind Turbines", "Renewables"),
            ("Bharat Switchgear", "Electrical"),
            ("Kinetix Hydraulics", "Industrial"),
            ("Gujarat InfraWorks", "EPC"),
        ]
        for idx, (name, sector) in enumerate(clients, 1):
            ClientPartner.objects.update_or_create(name=name, defaults={"sector": sector, "sort_order": idx})

        # 8. Supply & Export Regions
        regions = [
            ("Ahmedabad", "Gujarat", "180+", True, False, 1),
            ("Vadodara", "Gujarat", "55+", False, False, 2),
            ("Surat", "Gujarat", "40+", False, False, 3),
            ("Pune", "Maharashtra", "35+", False, False, 4),
            ("Mumbai", "Maharashtra", "28+", False, False, 5),
            ("Chennai", "Tamil Nadu", "18+", False, False, 6),
            ("Stuttgart / Munich", "Germany", "15+", False, True, 7),
            ("Dubai / Jebel Ali", "UAE", "22+", False, True, 8),
        ]
        for loc, state, count, hq, exp, order in regions:
            SupplyRegion.objects.update_or_create(
                location_name=loc,
                defaults={"state_or_country": state, "deliveries_count": count, "is_hq": hq, "is_export": exp, "sort_order": order},
            )

        # 9. Blog Posts
        posts = [
            {
                "title": "Why 10-Axis Robotic TIG Welding Transforms Stainless & EV Assemblies",
                "slug": "robotic-tig-welding-advantages",
                "category": "Fabrication",
                "excerpt": "How automated multi-axis GTAW cells improve repeatability, weld aesthetics, and delivery lead times for OEM buyers.",
                "content": "Manual TIG welding delivers excellent quality, but on repeat production batches for EV battery trays, telecom frames, and food/pharma skids, consistency is everything.\n\nA 10-axis robotic TIG welding cell synchronizes torch orientation with a rotary positioner so every seam stays in the optimal flat welding position. The result: lower heat input distortion, zero spatter, predictable penetration, and up to 3× faster cycle times.\n\nAt Amar Fabricators & Engineers, our robotic cell complements our ASME & EN qualified manual welders so customers get the best of both flexibility and automation.",
                "read_time": "4 min read",
                "image_path": "images/manu-cap-6.png",
            },
            {
                "title": "Post-Weld Machining on Large VMC Centers: Holding ±0.02 mm on Fabricated Frames",
                "slug": "post-weld-vmc-machining-tolerances",
                "category": "Machining",
                "excerpt": "Understanding why thermal distortion happens during welding — and how a 2600mm VMC restores datum accuracy.",
                "content": "Even with optimized weld sequencing and heavy fixtures, welding introduces thermal stress into structural steel assemblies.\n\nFor OEM machinery bases, gearboxes, and bearing seats, critical datums must be machined after welding (and after stress relieving where specified). With a 2600 × 1500 × 800 mm CNC VMC envelope, our machine shop finishes large weldments in a single setup, locking in flatness and parallelism.",
                "read_time": "5 min read",
                "image_path": "images/manu-cap-3.png",
            },
            {
                "title": "Portable CMM vs Conventional Gauging for Heavy Fabrications",
                "slug": "portable-cmm-inspection-heavy-parts",
                "category": "Quality",
                "excerpt": "Bringing lab-grade 3D laser metrology directly to 2400 mm welded assemblies on the shopfloor.",
                "content": "Moving a 4-ton skid or gearbox frame into a climate-controlled CMM room is slow and risky. Portable CMM arms eliminate that bottleneck.\n\nWith a 2400 mm inspection envelope, our quality engineers verify hole true positions, flange flatness, and angularity right at the machine bed — generating signed digital PDF reports required by European and Middle East export buyers.",
                "read_time": "3 min read",
                "image_path": "images/manu-cap-14.jpg",
            },
        ]
        for post in posts:
            BlogPost.objects.update_or_create(slug=post["slug"], defaults=post)

        # 10. FAQs
        faqs = [
            ("Capabilities", "What is your maximum CNC VMC and CNC turning capacity?", "Our CNC Vertical Milling Centers handle components up to 2600 mm × 1500 mm × 800 mm. Our heavy CNC turning centers accommodate parts up to 1000 mm (1 meter) diameter.", 1),
            ("Capabilities", "What hydraulic press tonnage do you operate?", "We operate a hydraulic press rated up to 1000 tons force for heavy plate bending, forming, and deep drawing.", 2),
            ("Quality", "Are your welding procedures third-party certified?", "Yes. We follow approved Welding Procedure Specifications (WPS/PQR) and our welders are third-party qualified as per ASME Section IX and EN 9606 standards.", 1),
            ("Quality", "Do you provide CMM dimensional reports with shipments?", "Yes. Our Portable CMM covers up to 2400 mm diameter and generates digital inspection reports for critical GD&T features.", 2),
            ("Materials", "Which material grades do you routinely fabricate?", "We work with Carbon Steel (IS 2062 / ASTM A36), Alloy Steels, Corrosion-Resistant Stainless Steel (SS 304 / 316L), and Aluminum alloys (5083 / 6061).", 1),
            ("RFQ", "What file formats should I upload for a quick quotation?", "We accept PDF drawings with tolerances along with STEP, IGES, DWG, or DXF files for accurate nesting, machining time estimation, and costing.", 1),
            ("RFQ", "What is your typical RFQ response time?", "Our engineering desk reviews drawings and delivers commercial quotations within 24 to 48 business hours.", 2),
            ("Export", "Do you export finished assemblies outside India?", "Yes. We ship worldwide using ISPM-15 fumigated seaworthy wooden crating, VCI anti-corrosion protection, and full EN 10204 3.1 documentation.", 1),
        ]
        for cat, q, a, order in faqs:
            FAQ.objects.update_or_create(question=q, defaults={"category": cat, "answer": a, "sort_order": order})

        # 11. Job Openings
        jobs = [
            {
                "title": "CNC VMC Setter & Operator",
                "department": "CNC Machining",
                "job_type": "Full Time",
                "location": "Vatva GIDC, Ahmedabad",
                "experience": "3–6 Years",
                "summary": "Operate and set up large-envelope CNC Vertical Milling Centers (Fanuc/Siemens controls) for welded industrial components.",
                "description": "We are looking for an experienced VMC setter capable of dial-indicating large welded frames, reading GD&T drawings, and selecting carbide tooling for MS/SS.",
                "requirements": "3+ years on Fanuc or Siemens VMC\nAbility to read complex engineering drawings & GD&T\nKnowledge of offsets, work coordinates & edge finders",
                "benefits": "Competitive monthly salary\nPerformance & overtime incentives\nSafe ISO 9001:2015 certified shopfloor",
            },
            {
                "title": "ASME Qualified TIG / MIG Welder",
                "department": "Welding & Fabrication",
                "job_type": "Full Time",
                "location": "Vatva GIDC, Ahmedabad",
                "experience": "2–5 Years",
                "summary": "Perform structural and precision GTAW/GMAW welding on carbon steel, stainless steel, and aluminum assemblies.",
                "description": "Join our fabrication bay executing export-grade frames, skids, and precision enclosures under approved WPS/PQR standards.",
                "requirements": "Hands-on experience in TIG (GTAW) and MIG (GMAW)\nPrevious ASME Sec IX / EN qualification preferred\nCommitment to weld cleanliness & safety PPE",
                "benefits": "Third-party certification sponsorship\nStable long-term career growth\nAnnual bonus & PF benefits",
            },
            {
                "title": "Quality Assurance Engineer (CMM)",
                "department": "Quality & Metrology",
                "job_type": "Full Time",
                "location": "Vatva GIDC, Ahmedabad",
                "experience": "2–5 Years",
                "summary": "Handle incoming MTC verification, stage inspection, welding visual checks, and Portable CMM reporting.",
                "description": "Own inspection dossiers for domestic and export OEM shipments, working directly with production leads and third-party inspectors.",
                "requirements": "Diploma / B.E. Mechanical Engineering\nExperience with Vernier, Micrometer, Bore Gauge & Portable CMM\nFamiliarity with ISO 9001:2015 documentation",
                "benefits": "Exposure to European export QA standards\nDirect mentorship from senior engineering leadership",
            },
        ]
        for j in jobs:
            JobOpening.objects.update_or_create(title=j["title"], defaults=j)

        # 12. Seed sample inbox records so CMS looks alive for demo
        if not Contact.objects.exists():
            Contact.objects.create(
                fullname="Rohan Mehta",
                company="VoltMotion Mobility Pvt. Ltd.",
                email="rohan.mehta@example.com",
                phone="9825012345",
                subject="RFQ: Aluminum EV Battery Frame (50 Units/Month)",
                message="Looking for a long-term fabrication partner for welded Alu 5083 battery frames with VMC finish machining and CMM reports.",
                status="New",
            )
            Contact.objects.create(
                fullname="Priya Nair",
                company="Indus PetroTech",
                email="priya.nair@example.com",
                phone="9898011223",
                subject="RFQ: Heavy Skid Baseplate (IS 2062 E350)",
                message="Need quote for 4 pump skids (~3.2 tons each) with C5-M epoxy painting. Delivery required at Jamnagar.",
                status="Quoted",
            )

        if not VendorRegistration.objects.exists():
            VendorRegistration.objects.create(
                company_name="Shree Steel Alloys",
                contact_person="Kiran Desai",
                phone="9879045678",
                email="sales@shreesteel.example.com",
                supply_category="SS 304/316L Plates & EN 10204 3.1 MTC Stock",
                years_in_business=14,
                description="Stockist and supplier of certified stainless and carbon steel plates across Ahmedabad GIDC.",
                status="Pending",
            )

        if not NewsletterSubscriber.objects.exists():
            NewsletterSubscriber.objects.create(email="procurement@example-oem.com")
            NewsletterSubscriber.objects.create(email="engineering@example-energy.com")

        # 13. Materials & Finishes Guide
        materials_data = [
            ("IS 2062 E250 / E350", "Carbon Steel", "IS 2062 / ASTM A36 / EN S235", "7.85", "Yield 250–350 MPa · Tensile 410–490 MPa", "GMAW / SMAW per AWS D1.1", "Structural skids, frames, telecom brackets, baseplates", 1),
            ("ASTM A516 Gr. 70", "Carbon Steel", "ASTM A516 / P355GH", "7.85", "Yield 260 MPa · Tensile 485–620 MPa", "Approved WPS + PWHT as required", "Oil & gas pressure assemblies, heavy manifolds", 2),
            ("Stainless Steel 304 / 304L", "Stainless Steel", "ASTM A240 / EN 1.4307", "7.93", "Corrosion resistant · Good weldability", "GTAW / Robotic TIG with Argon purge", "Industrial enclosures, export frames, utility gear", 3),
            ("Stainless Steel 316 / 316L", "Stainless Steel", "ASTM A240 / EN 1.4404", "7.93", "High chloride & marine resistance", "ASME Sec IX qualified GTAW/GMAW", "Offshore Oil & Gas, chemical & export OEM assemblies", 4),
            ("EN8 / EN24 Alloy Steel", "Alloy Steel", "BS 970 / AISI 1040 & 4340", "7.85", "High tensile · Machinable & heat treatable", "Preheat recommended prior to welding", "CNC turned shafts, flanges, hubs, gearbox parts", 5),
            ("Aluminium 5083 / 6061-T6", "Aluminium", "ASTM B209 / EN AW-5083", "2.70", "Lightweight · High strength-to-weight", "AC Robotic TIG / Pulsed MIG", "EV battery trays, mobile enclosures, telecom mounts", 6),
            ("Epoxy Primer + PU Topcoat (C5-M)", "Coating", "ISO 12944 C4 / C5-M", "—", "DFT 180–280 μm · High salt-spray life", "Sa 2.5 abrasive blast surface prep", "Marine, offshore, wind & outdoor telecom structures", 7),
            ("Pickling & Passivation", "Coating", "ASTM A380 / A967", "—", "Restores passive Cr₂O₃ oxide layer", "Post-weld chemical treatment", "SS 304 / 316L export frames & zero-rust assemblies", 8),
        ]
        for name, fam, std, dens, props, weld, apps, order in materials_data:
            MaterialGrade.objects.update_or_create(
                name=name,
                defaults={
                    "family": fam, "standards": std, "density_g_cm3": dens,
                    "key_properties": props, "welding_notes": weld,
                    "typical_applications": apps, "sort_order": order,
                },
            )

        # 14. Technical Downloads
        downloads_data = [
            ("Company Profile & Capabilities Brochure", "Brochure", "AF-BRO-2026", "Overview of Amar Fabricators & Engineers (Est. 1984), sectors served, and plant capabilities.", "PDF", "3.4 MB", 1),
            ("ISO 9001:2015 Quality Certificate", "Quality", "AF-QMS-9001", "Current ISO 9001:2015 quality management system accreditation summary.", "PDF", "640 KB", 2),
            ("Machine Park & Lifting Capacity Sheet", "Machinery", "AF-EQP-04", "Complete list of CNC Turning, VMC (2600mm), 1000T Hydraulic Press, Robotic TIG & CMM envelopes.", "PDF", "1.1 MB", 3),
            ("Standard Machining & Fabrication Tolerances", "Engineering", "AF-TOL-02", "Reference chart for ISO 2768-mK machining tolerances, welded frame flatness & bore alignment.", "PDF", "890 KB", 4),
            ("Welding WPS / PQR Qualification Summary", "Welding", "AF-WLD-09", "Summary of ASME Section IX & EN 9606 qualified welding procedures for CS, SS & Aluminium.", "PDF", "720 KB", 5),
            ("Export Packaging & ISPM-15 Specification", "Brochure", "AF-EXP-01", "Seaworthy crating, VCI anti-corrosion protection, and EN 10204 3.1 dossier checklist.", "PDF", "510 KB", 6),
        ]
        for title, cat, code, summary, fmt, size, order in downloads_data:
            TechnicalDownload.objects.update_or_create(
                title=title,
                defaults={
                    "category": cat, "file_code": code, "summary": summary,
                    "file_format": fmt, "file_size": size, "sort_order": order,
                },
            )

        self.stdout.write(self.style.SUCCESS("Phase 2 demo data seeded successfully!"))
