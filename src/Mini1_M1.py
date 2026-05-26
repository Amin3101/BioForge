############################################
#           BioForge Project               #
#        Complete Processing Pipeline      #
############################################


# ===========================
# ماژول ۱: Parser & Validator
# ===========================
def parse_and_validate_fasta(fasta_content):
    """
    ماژول ۱: پردازش و اعتبارسنجی ورودی FASTA
    (بدون استفاده از raise)
    """
    result={}

    # 1) بررسی نوع ورودی
    if not isinstance(fasta_content, str):
        print( "Input must be a string.")
        return result

    # 2) بررسی خالی نبودن
    if fasta_content.strip() == "":
        print( "Input string is empty.")
        return result

    # 3) تبدیل به خطوط
    lines = fasta_content.strip().splitlines()

    if len(lines)<2:
        return "FASTA input must contain atleast a header and one sequence line."

    # 4) بررسی هدر FASTA
    header = lines[0].strip()
    if not header.startswith("<"):
        print( "FASTA header must start with <")
        return result


    seq_id = header[1:].strip()
    raw_sequence=""

    # 5) اتصال خطوط بعد و پاک‌سازی
    for i in range(1,len(lines)):
        raw_sequence += "".join(lines[i:])
    raw_sequence = raw_sequence.replace(" ", "").upper()

    # 6) حذف کاراکترهای غیر A/T/C/G
    cleaned_sequence = ""
    for base in raw_sequence:
        if base in ["A", "T", "C", "G"]:
            cleaned_sequence += base

    # 7) خروجی استاندارد
    result= {
        "id": seq_id,
        "sequence": cleaned_sequence
    }
    return result

