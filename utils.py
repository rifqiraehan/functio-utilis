def konversi_suhu(nilai, dari, ke):
    dari, ke = dari.lower(), ke.lower()

    if dari not in ("c", "f", "k") or ke not in ("c", "f", "k"):
        return "Satuan tidak valid. Gunakan hanya C, F, atau K."

    if dari == "k" and nilai < 0:
        return "Nilai suhu tidak boleh negatif dalam Kelvin."

    if dari == "c":
        celsius = nilai
    elif dari == "f":
        celsius = (nilai - 32) * 5 / 9
    elif dari == "k":
        celsius = nilai - 273.15

    if ke == "c":
        return celsius
    elif ke == "f":
        return (celsius * 9 / 5) + 32
    elif ke == "k":
        return celsius + 273.15