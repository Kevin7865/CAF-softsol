def standardize_company_name(company_name):
    """
    Standardizes company name variations to 'CAF SoftSol India Pvt Ltd.'
    """

    if company_name is None or not isinstance(company_name, str):
        return None

    company_name = company_name.strip()
    if not company_name:
        return None

    name_lower = company_name.lower()

    if not name_lower.startswith("caf"):
        return None

    standard_name = "CAF SoftSol India Pvt Ltd."

    caf_keywords = [
        "softsol",
        "soft sol",
        "solution",
        "softsolution",
        "software solution",
        "software solutions"
    ]

    for keyword in caf_keywords:
        if keyword in name_lower:
            return standard_name

    return standard_name


# -------- PRINT-BASED EXECUTION --------
if __name__ == "__main__":
    print("=" * 50)
    print("Company Name Standardizer")
    print("=" * 50)

    company = input("Enter company name: ")

    result = standardize_company_name(company)

    if result:
        print("\nStandardized Name:")
        print(result)
    else:
        print("\nInvalid or Non-CAF company name")