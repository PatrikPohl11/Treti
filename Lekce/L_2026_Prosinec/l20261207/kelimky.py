l_kelimek = input("zadej co chces pit  ").strip()
r_kelimek = input("zadej co chces pit  ").strip()

print("puvodne: ",l_kelimek," v Levem a ",r_kelimek,"v Pravem")

l_kelimek, r_kelimek = r_kelimek, l_kelimek

print("po vymene:",l_kelimek,"v levem a ",r_kelimek,"v pravem")