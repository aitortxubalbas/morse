letras = (
    "a","b","c","d","e","f","g","h","i","j",
    "k","l","m","n","o","p","q","r","s","t",
    "u","v","w","x","y","z", " "
)

morse = (
    ".-","-...","-.-.","-..",".","..-.","--.","....",
    "..",".---","-.-",".-..","--","-.","---",".--.",
    "--.-",".-.","...","-","..-","...-",".--","-..-",
    "-.--","--..", "/"
)

txt_a_morse = dict(zip(letras, morse))
morse_a_txt = dict(zip(morse, letras))


accion = input("¿Quieres convertir de morse a texto? (s/n): ")
es_morse_a_txt = accion.lower() == "s"

entrada = input("Dime que quieres convertir: ").lower()

if es_morse_a_txt:
    resultado = ""
    for codigo in entrada.split():
        resultado += morse_a_txt.get(codigo, "?")
    print("Resultado:", resultado)
else:
    resultado = ""
    for char in entrada:
        resultado += txt_a_morse.get(char, "?") + " "
    print("Resultado:", resultado)