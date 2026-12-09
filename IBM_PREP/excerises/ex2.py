def clean_string(text: str) -> str:
    clean = text.strip().lower().replace(" ", "_")
    print(clean)
    return clean

clean_string("  Hello World  ")
# "hello_world"

clean_string("IBM Coding Assessment")
# "ibm_coding_assessment"

clean_string("  SOFTWARE ENGINEER ")
# "software_engineer"