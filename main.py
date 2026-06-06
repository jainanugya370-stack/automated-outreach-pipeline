from services.ocean_service import OceanService
from services.prospeo_service import ProspeoService
from services.eazyreach_service import EazyreachService
from services.brevo_service import BrevoService

from utils.logger import logger


def main():

    print("\n===== AUTOMATED OUTREACH PIPELINE =====\n")

    seed_domain = input(
        "Enter company domain (example: openai.com): "
    ).strip()

    if not seed_domain:
        print("Invalid domain.")
        return

    ocean = OceanService()
    prospeo = ProspeoService()
    eazyreach = EazyreachService()
    brevo = BrevoService()

    contacts = []

    try:

        print("\n[STEP 1] Finding similar companies...")

        company_domains = ocean.get_similar_companies(
            seed_domain
        )

        print(
            f"Found {len(company_domains)} similar companies"
        )

        if not company_domains:
            print("No companies found.")
            return

    except Exception as e:

        logger.error(
            f"Ocean.io Error: {str(e)}"
        )

        print(f"Error: {e}")
        return

    print("\n[STEP 2] Finding decision makers...")

    for company_domain in company_domains:

        print(
            f"\nProcessing company: {company_domain}"
        )

        try:

            people = prospeo.find_decision_makers(
                company_domain
            )

            if not people:
                print(
                    f"No decision makers found for {company_domain}"
                )
                continue

            for person in people:

                try:

                    name = person.get(
                        "name",
                        "Unknown"
                    )

                    title = person.get(
                        "title",
                        "Unknown"
                    )

                    linkedin = person.get(
                        "linkedin"
                    )

                    if not linkedin:
                        continue

                    print(
                        f"Resolving email for {name}"
                    )

                    email_data = (
                        eazyreach.get_verified_email(
                            linkedin
                        )
                    )

                    email = email_data.get(
                        "email"
                    )

                    if not email:
                        continue

                    contacts.append({
                        "company": company_domain,
                        "name": name,
                        "title": title,
                        "linkedin": linkedin,
                        "email": email
                    })

                    logger.info(
                        f"Contact Added: {email}"
                    )

                except Exception as e:

                    logger.error(
                        f"Eazyreach Error: {str(e)}"
                    )

                    print(
                        f"Email lookup failed: {e}"
                    )

        except Exception as e:

            logger.error(
                f"Prospeo Error: {str(e)}"
            )

            print(
                f"Failed processing {company_domain}"
            )

    print("\n[STEP 3] Removing duplicate emails...")

    unique_contacts = {}

    for contact in contacts:
        unique_contacts[
            contact["email"]
        ] = contact

    contacts = list(
        unique_contacts.values()
    )

    print(
        f"Unique Contacts Found: {len(contacts)}"
    )

    if not contacts:

        print(
            "\nNo valid contacts found."
        )

        return

    print(
        "\n========== SAFETY CHECKPOINT =========="
    )

    for index, contact in enumerate(
            contacts,
            start=1
    ):

        print(
            f"""
{index}.
Name     : {contact['name']}
Title    : {contact['title']}
Company  : {contact['company']}
Email    : {contact['email']}
"""
        )

    print(
        f"\nTotal Emails To Send: {len(contacts)}"
    )

    confirm = input(
        "\nProceed with email sending? (yes/no): "
    ).lower()

    if confirm != "yes":

        print(
            "\nPipeline stopped."
        )

        return

    print(
        "\n[STEP 4] Sending emails..."
    )

    success_count = 0
    failure_count = 0

    for contact in contacts:

        try:

            brevo.send_email(
                recipient_email=contact["email"],
                recipient_name=contact["name"],
                company_name=contact["company"]
            )

            success_count += 1

            print(
                f"✓ Sent -> {contact['email']}"
            )

            logger.info(
                f"Email Sent: {contact['email']}"
            )

        except Exception as e:

            failure_count += 1

            print(
                f"✗ Failed -> {contact['email']}"
            )

            logger.error(
                f"Brevo Error: {str(e)}"
            )

    print(
        "\n========== PIPELINE COMPLETE =========="
    )

    print(
        f"Successful Emails : {success_count}"
    )

    print(
        f"Failed Emails     : {failure_count}"
    )

    print(
        f"Total Processed   : {len(contacts)}"
    )


if __name__ == "__main__":
    main()