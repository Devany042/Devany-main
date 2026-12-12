def clean_email(raw_email):
    email = raw_email.strip().lower()
    at_pos = email.find('@')
    user = email[:at_pos]
    return email, user

def make_display_name(email_user):
    return email_user.replace('.', ' ').title()

def main():
    raw_name = input("Enter name (like sarah.davis): ")
    raw_email = input("Enter email: ")
    job_title = input("Enter job title: ")

    clean_title = job_title.capitalize()
    email, email_user = clean_email(raw_email)
    display_name = make_display_name(email_user)

    print(f"\nDisplay name: {display_name}")
    print(f"Email: {email}")
    print(f"Username: {email_user}")
    print(f"Job title: {clean_title}")

if __name__ == "__main__":
    main()
