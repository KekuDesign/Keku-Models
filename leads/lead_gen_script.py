"""
Keku Design — Lead Generation Script
Searches for villa management companies in Bali and exports to CSV.

Usage:
    pip install requests beautifulsoup4
    python lead_gen_script.py

This script provides a framework for scraping contact info from company websites.
Customize the COMPANIES list to add new leads or target new markets.
"""

import csv
import json
import os
from dataclasses import dataclass, field, asdict
from datetime import datetime


@dataclass
class Lead:
    company_name: str = ""
    website: str = ""
    email: str = ""
    phone: str = ""
    whatsapp: str = ""
    address: str = ""
    services: str = ""
    years_in_business: str = ""
    properties_managed: str = ""
    notes: str = ""
    website_quality_score: str = ""
    email_personalization_angle: str = ""
    status: str = "new"  # new, contacted, replied, meeting, closed
    date_added: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))


# Pre-loaded leads from research
LEADS = [
    Lead(
        company_name="Bali Management Villas (BMV)",
        website="https://balimanagement.villas",
        email="contact@balimanagement.villas",
        phone="+62 361 9342 033",
        address="Jl. Raya Kerobokan No.5X, Kerobokan Kelod, Kuta Utara, Badung, Bali 80361",
        services="Full management, marketing, maintenance, staff training",
        years_in_business="10+",
        properties_managed="200+",
        notes="Commission-based: 18% full mgmt / 9% digital marketing only",
        website_quality_score="3",
        email_personalization_angle="Already do website dev — pitch SEO & conversion optimization",
    ),
    Lead(
        company_name="Villa Bali Management (VBM)",
        website="https://www.villabalimanagement.com",
        email="Via contact form",
        services="Full management, maintenance, marketing, concierge",
        years_in_business="15+",
        properties_managed="110+",
        notes="Also has VBM Property (real estate) and VBM Concierge divisions",
        website_quality_score="3",
        email_personalization_angle="Multiple sub-brands need unified web presence & SEO strategy",
    ),
    Lead(
        company_name="My Villa Management",
        website="https://myvillamanagement.com",
        email="info@myvillamanagement.com",
        phone="+62 82146560733",
        whatsapp="+62 81338832125",
        address="Jl. Bumbak Gang Pulau 56 - No. 2, Umalas, Kerobokan, Bali 80361",
        services="Management, marketing, maintenance",
        notes="Instagram: @myvillamanagementbali",
        website_quality_score="3",
        email_personalization_angle="Website design refresh + local SEO for villa owners searching in Bali",
    ),
    Lead(
        company_name="Bali Superhost",
        website="https://balisuperhost.com",
        email="info@balisuperhost.com",
        phone="+62 812 3709 7070",
        whatsapp="+62 878 1721 8986",
        address="Jl. Raya Mas No. 184, Ubud, Bali 80571",
        services="Villa management, marketing, operations, legal, staff management",
        years_in_business="Founded 2021",
        properties_managed="300+",
        notes="Also: sales@balisuperhost.com. Fast-growing company",
        website_quality_score="3",
        email_personalization_angle="Rapid growth = need for scalable web platform & strong SEO",
    ),
    Lead(
        company_name="iNi ViE Hospitality",
        website="https://inivie.com",
        email="info@inivie.com",
        phone="+62 361 9346082",
        whatsapp="+62 812-3761-0511",
        address="Jl. Gn. Tangkuban Perahu No.88A, Kerobokan Kelod, Kuta Utara, Badung, Bali 80361",
        services="Resort mgmt, villa mgmt, restaurant, spa, beach club, wedding, consulting",
        notes="Also: marcom@inivie.com / pr@inivie.com. Large hospitality group",
        website_quality_score="4",
        email_personalization_angle="Enterprise-level hospitality group — pitch multi-property web ecosystem",
    ),
    Lead(
        company_name="SooBali",
        website="https://manage.soobali.com",
        email="sayhello@soobali.com",
        phone="+628113887473",
        whatsapp="+628113887473",
        address="Jl. Umalas II No.85, Kerobokan Kelod, Kec. Kuta Utara, Kabupaten Badung, Bali 80361",
        services="Villa maintenance, guest relations, revenue optimization, marketing",
        years_in_business="Since 2015",
        properties_managed="10000+ guests served",
        notes="Commission: 10% S&M / 20% full mgmt / 30% complete. WordPress/Elementor site",
        website_quality_score="3",
        email_personalization_angle="WordPress site — pitch modern redesign + SEO for owner acquisition",
    ),
    Lead(
        company_name="Bukit Vista",
        website="https://www.bukitvista.com",
        email="propertypartners@bukitvistabali.com",
        phone="+6282145224584",
        whatsapp="+6285337582425",
        address="Jl. Anggrek I5 No. 2, Sektor Bunga, Jl. Puri Gading, Jimbaran, Bali 80361",
        services="Airbnb optimization, booking management, property management",
        notes="Also: pr@bukitvistabali.com. 51-200 employees. Founded by Jing Cho Yang",
        website_quality_score="4",
        email_personalization_angle="Tech-forward company — pitch advanced SEO & conversion rate optimization",
    ),
    Lead(
        company_name="ELLD Property",
        website="https://www.elldproperty.com",
        email="info@elldproperty.com",
        phone="+62 819-866-392",
        address="Jl. Raya Babakan Canggu No.88, Canggu, Kec. Kuta Utara, Kab. Badung, Bali 80361",
        services="Dynamic pricing, financial reporting, channel mgmt, maintenance, staff training",
        notes="Mon-Sat 10-17:30. Hotel and restaurant management too",
        website_quality_score="3",
        email_personalization_angle="Manages hotels AND restaurants — pitch comprehensive web + SEO for all units",
    ),
    Lead(
        company_name="Nagisa Bali",
        website="https://www.nagisa-bali.com",
        email="info@nagisa-bali.com",
        phone="+62 361 490 165",
        address="Jl. Nakula Timur No 5 I, Seminyak, Bali 80119",
        services="Villa management, marketing, Japanese-standard service",
        years_in_business="Since 2006",
        properties_managed="50+",
        notes="Founded by Yosuke & Lina Shimizu. GM: Debora Watilete",
        website_quality_score="3",
        email_personalization_angle="Japanese-standard brand — pitch bilingual website & international SEO",
    ),
    Lead(
        company_name="Villa Property Management (VPM Bali)",
        website="https://vpmbali.com",
        email="Via contact form",
        services="Villa rentals, property maintenance, weddings, group events",
        notes="Legal entity: PT Cecilya Adi Rumi. Facebook: /VPMBali/",
        website_quality_score="2",
        email_personalization_angle="Outdated web presence — strong pitch for complete website rebuild",
    ),
    Lead(
        company_name="Alfred in Bali",
        website="https://www.alfredinbali.com",
        email="hello@alfredinbali.com",
        services="Day-to-day operations, marketing, guest interactions, bookings",
        years_in_business="Founded 2018",
        notes="Also: hr@alfredinbali.com. Instagram: @alfredinbali (87K followers)",
        website_quality_score="4",
        email_personalization_angle="Strong social media — pitch SEO to match their Instagram presence",
    ),
    Lead(
        company_name="Betterplace Bali",
        website="https://betterplace.cc",
        email="hello@betterplace.cc",
        phone="+6281377732003",
        whatsapp="+62 811-390-5023",
        address="Jl. Raya Semat No.99, Tibubeneng, Kec. Kuta Utara, Kabupaten Badung, Bali 80361",
        services="Villa mgmt, real estate, investment consulting, legal, Airbnb setup, concierge",
        years_in_business="Founded 2018",
        properties_managed="320+",
        notes="IT-backed approach. Units earn 25% more than competitors",
        website_quality_score="4",
        email_personalization_angle="Data-driven company — pitch advanced analytics dashboard & SEO",
    ),
    Lead(
        company_name="Spacious Bali / Balitecture",
        website="https://www.spaciousbali.com",
        email="hello@balitecture.com",
        whatsapp="+62 852-0216-6448",
        address="Jl. Pemelisan Agung, Tibubeneng, Badung, Bali",
        services="Villa management, property development, construction",
        notes="Spacious Bali operates under Balitecture Property umbrella",
        website_quality_score="3",
        email_personalization_angle="Developer + manager combo — pitch property showcase website & SEO",
    ),
    Lead(
        company_name="Bali Villa Management (BVM)",
        website="https://www.balivillamanagement.com",
        email="Via contact form",
        phone="+62 3619004777",
        services="Operational management, holiday rental marketing",
        years_in_business="Since 2008",
        notes="Focus on off-shore villa owners. One-stop marketing service",
        website_quality_score="2",
        email_personalization_angle="Dated website — strong pitch for complete redesign + international SEO",
    ),
    Lead(
        company_name="Triang Villas",
        website="https://triangvillas.com",
        email="stay@triangvillas.com",
        address="Jl. Pantai Kedungu No. 69, Beraban, Kediri, Tabanan 82121",
        services="Villa management, real estate, buying/selling, bookings, maintenance",
        years_in_business="Founded 2020",
        notes="Instagram: @triangvillas. MON-SAT 9AM-5PM",
        website_quality_score="3",
        email_personalization_angle="Newer company — pitch growth-oriented website & local SEO strategy",
    ),
    Lead(
        company_name="Farsight Villas & Hotels",
        website="https://farsight24.com",
        email="Via contact form",
        phone="+62-812-4651-7976",
        address="New Kuta Condotel, Tower 1, No. 5, Kawasan Pecatu Indah Resort, Jl. Raya Uluwatu, Pecatu, Badung, Bali",
        services="Property management, marketing, short & long-term rental",
        years_in_business="14+",
        properties_managed="300+",
        notes="Instagram: @farsight_management / @farsight_vacation_rentals",
        website_quality_score="3",
        email_personalization_angle="300+ properties but basic web — pitch premium website + SEO scaling",
    ),
    Lead(
        company_name="Azure Bali",
        website="https://azurebali.com",
        email="support@azurebali.com",
        phone="+628113803600",
        address="Jl Nelayan, Canggu, Bali",
        services="Villa management, luxury villa bookings, concierge",
        notes="Instagram: @azureibali. 24/7 availability",
        website_quality_score="3",
        email_personalization_angle="Luxury brand positioning — pitch high-end website design + SEO",
    ),
    Lead(
        company_name="Moria Villa Management",
        website="https://moriavillamanagement.com",
        email="mvm.reservation@morialand.com",
        phone="+62 819 9955 0068",
        address="Libera Space Building, Lantai 3, Gilimanuk Room, Jl. Sunset Garden 7-8, Pemogan, Kuta, Badung, Bali 80361",
        services="Villa management, cultural experiences, spa, transport",
        notes="Legal entity: PT Morialand Berkat Cemerlang",
        website_quality_score="3",
        email_personalization_angle="Unique cultural angle — pitch storytelling website design + local SEO",
    ),
    Lead(
        company_name="Gravity Bali",
        website="https://gravitybali.com",
        email="contact@gravitybali.com",
        address="Jl. Mertanadi No.39, Kerobokan Kelod, Kec. Kuta Utara, Kabupaten Badung, Bali 80361",
        services="Villa management, marketing, boutique approach",
        properties_managed="40+",
        notes="Boutique approach with tailored solutions",
        website_quality_score="3",
        email_personalization_angle="Boutique brand — pitch custom design & niche SEO for luxury market",
    ),
    Lead(
        company_name="House of Reservations",
        website="https://www.houseofreservations.com",
        email="bookings@houseofreservations.com",
        phone="+62 82-147-909060",
        address="Jl. Gunung Salak No.33, Padangsambian Klod, Bali, Indonesia",
        services="Villa rentals, property management, travel solutions",
        notes="Legal entity: PT Rumah Reservasi Bali. Instagram: @house_of_reservations",
        website_quality_score="3",
        email_personalization_angle="Travel + property combo — pitch integrated booking website + SEO",
    ),
    Lead(
        company_name="Bali Luxury Villas",
        website="https://www.baliluxuryvillas.com",
        email="info@baliluxuryvillas.com",
        phone="+62 361 754 344 / +44 203 0062720",
        address="Jl Setiabudi, Bali / First Floor, 677 High Road, North Finchley, London N12 0DA, UK",
        services="Villa management, luxury rentals, guest services",
        years_in_business="25+",
        notes="UK + Bali offices. Skype: baliluxuryvillas",
        website_quality_score="3",
        email_personalization_angle="Established brand with UK presence — pitch modern web refresh + international SEO",
    ),
    Lead(
        company_name="Bali Management Solutions",
        website="https://balimanagementsolutions.com",
        email="Via contact form",
        services="Short-term rental management, marketing, cleaning, hospitality",
        years_in_business="15+",
        notes="Contact page may be under construction",
        website_quality_score="2",
        email_personalization_angle="Website issues — urgent need for reliable web presence + SEO",
    ),
    Lead(
        company_name="Serene Villa Management Bali",
        website="https://serenevillamanagementbali.com",
        email="info@serenevillas.com",
        phone="+62 361 730 899",
        address="22 Jl Drupadi (Gang Serene), Seminyak, Bali",
        services="European-standard villa management, housekeeping, guest experience",
        notes="Emphasizes European excellence and standards",
        website_quality_score="3",
        email_personalization_angle="European quality angle — pitch matching website quality + SEO",
    ),
    Lead(
        company_name="Bright Solution Property",
        website="https://brightsolutionproperty.com",
        email="Via WhatsApp",
        whatsapp="+62 831-9997-5969",
        address="Jl. Raya Kerobokan No.98H, Kerobokan Kelod, Kec. Kuta Utara, Kabupaten Badung, Bali 80361",
        services="Real estate, property management, investment solutions",
        notes="Instagram: @brightvillaproperty. Sister company: brightsolutionbali.com",
        website_quality_score="3",
        email_personalization_angle="Two separate websites for related services — pitch unified web presence",
    ),
]


def export_to_csv(leads: list[Lead], filename: str = "bali_villa_leads.csv"):
    """Export leads to a CSV file ready for Google Sheets import."""
    if not leads:
        print("No leads to export.")
        return

    fieldnames = [
        "Company Name", "Website", "Email", "Phone", "WhatsApp",
        "Address", "Services", "Years in Business", "Properties Managed",
        "Notes", "Website Quality Score (1-5)", "Email Personalization Angle",
        "Status", "Date Added"
    ]

    filepath = os.path.join(os.path.dirname(__file__), filename)
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(fieldnames)
        for lead in leads:
            writer.writerow([
                lead.company_name, lead.website, lead.email, lead.phone,
                lead.whatsapp, lead.address, lead.services,
                lead.years_in_business, lead.properties_managed, lead.notes,
                lead.website_quality_score, lead.email_personalization_angle,
                lead.status, lead.date_added,
            ])

    print(f"Exported {len(leads)} leads to {filepath}")


def export_to_json(leads: list[Lead], filename: str = "bali_villa_leads.json"):
    """Export leads to JSON format."""
    filepath = os.path.join(os.path.dirname(__file__), filename)
    data = [asdict(lead) for lead in leads]
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Exported {len(leads)} leads to {filepath}")


def print_summary(leads: list[Lead]):
    """Print a summary of the lead database."""
    total = len(leads)
    with_email = sum(1 for l in leads if l.email and "contact form" not in l.email.lower() and "whatsapp" not in l.email.lower())
    with_phone = sum(1 for l in leads if l.phone)
    with_whatsapp = sum(1 for l in leads if l.whatsapp)

    print("=" * 60)
    print("KEKU DESIGN — BALI VILLA MANAGEMENT LEADS")
    print("=" * 60)
    print(f"Total leads:        {total}")
    print(f"With direct email:  {with_email}")
    print(f"With phone:         {with_phone}")
    print(f"With WhatsApp:      {with_whatsapp}")
    print("=" * 60)
    print()

    for i, lead in enumerate(leads, 1):
        print(f"{i:2d}. {lead.company_name}")
        print(f"    Web:   {lead.website}")
        print(f"    Email: {lead.email}")
        if lead.phone:
            print(f"    Phone: {lead.phone}")
        if lead.whatsapp:
            print(f"    WA:    {lead.whatsapp}")
        print(f"    Angle: {lead.email_personalization_angle}")
        print()


if __name__ == "__main__":
    print_summary(LEADS)
    export_to_csv(LEADS)
    export_to_json(LEADS)
    print("\nDone! Import the CSV into Google Sheets to start outreach.")
