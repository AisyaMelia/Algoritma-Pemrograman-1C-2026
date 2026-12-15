undangan = set()
webinar_a = set()
webinar_b = set()

# Ketik nama dipisah spasi, contoh: Andi Budi Citra
undangan = set(input("Undangan: ").split())
webinar_a = set(input("Peserta Webinar A: ").split())
webinar_b = set(input("Peserta Webinar B: ").split())

print("Semua peserta:", webinar_a | webinar_b)
print("Hadir di keduanya:", webinar_a & webinar_b)
print("Hanya salah satu:", webinar_a ^ webinar_b)
print("Tidak hadir:", undangan - (webinar_a | webinar_b))
