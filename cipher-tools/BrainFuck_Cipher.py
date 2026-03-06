def encrypt(text):
    result = ""

    for ch in text:
        val = ord(ch)

        # use loop to build value
        loop = val // 10
        rem = val % 10

        result += ">"  # move pointer
        result += "+" * loop  # loop counter
        result += "[>++++++++++<-]"  # multiply loop
        result += ">" + "+" * rem
        result += "."
        result += "<"

    return result


def decrypt(code):
    memory = [0] * 300
    pointer = 0
    i = 0
    output = ""

    while i < len(code):
        cmd = code[i]

        if cmd == ">":
            pointer += 1
        elif cmd == "<":
            pointer -= 1
        elif cmd == "+":
            memory[pointer] += 1
        elif cmd == "-":
            memory[pointer] -= 1
        elif cmd == ".":
            output += chr(memory[pointer])
        elif cmd == ",":
            pass
        elif cmd == "[":
            if memory[pointer] == 0:
                open_brackets = 1
                while open_brackets:
                    i += 1
                    if code[i] == "[":
                        open_brackets += 1
                    elif code[i] == "]":
                        open_brackets -= 1
        elif cmd == "]":
            if memory[pointer] != 0:
                close_brackets = 1
                while close_brackets:
                    i -= 1
                    if code[i] == "[":
                        close_brackets -= 1
                    elif code[i] == "]":
                        close_brackets += 1

        i += 1

    return output

if __name__ == "__main__":

    print("===== BrainFuck Cipher Tool =====")
    choice = input("Choose (E)ncrypt or (D)ecrypt: ").strip().upper()
    if choice not in ["E", "D"]:
        print("Invalid choice! Please enter E or D.")
        exit()
    text = input("Enter your message: ")

    if choice == "E":
        enc = encrypt(text)
        print("\nEncrypted Text:", enc)

    elif choice == "D":
        dec = decrypt(text)
        print("\nDecrypted Text:", dec)

    else:
        print("Invalid choice! Please enter E or D.")

