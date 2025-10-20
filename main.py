from tkinter import *
from tkinter import messagebox
import base64


def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

def save_and_encrypt_notes():
    title = entry_title.get()
    message =text_secret.get("1.0" , END)
    master_secret = entry_master_key.get()

    if len(title) == 0 or len(message) == 0 or len(master_secret) == 0:
        messagebox.showerror("Error", "Please enter all fields")
    else:
        #encryption
        message_encrypted = encode(master_secret, message)

        try:
            with open("mysecret.txt" , "a") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        except FileNotFoundError:
            with open ("mysecret.txt" , "w") as  data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        finally:
            entry_title.delete(0, END)
            text_secret.delete("1.0", END)
            entry_master_key.delete(0, END)




def decrypt_notes():
    message_encrypted =text_secret.get("1.0" ,END)
    master_secret=  entry_master_key.get()

    if len(message_encrypted) == 0 or len(master_secret) == 0:
        messagebox.showerror("Error", "Please enter all info")
    else:
        try:
            decrypted_message= decode(master_secret, message_encrypted)
            text_secret.delete("1.0" , END)
            text_secret.insert("1.0" , decrypted_message)
        except:
            messagebox.showinfo(title= "Error!" , message="Please enter encrypted text!")




#UI

FONT= "Helvetica" , 20 , "normal"
window = Tk()
window.geometry("390x690")
window.title("Secret Notes")
window.config(padx=20 , pady=20)
window.config(bg= "deep sky blue")


photo= PhotoImage(file= "topsecret.png")
photo_label= Label(image= photo)
photo_label.place(x= 120 , y= 40)


label_title = Label(text ="Enter your title" , )
label_title.config(width = 30)
label_title.place(x= 72, y= 200)
label_title.config(bg="black")
label_title.config(fg ="white")


entry_title = Entry(width= 30)
entry_title.place(x= 84, y=224)
entry_title.focus()


label_secret = Label(text = "Enter your secret")
label_secret.config(width = 30)
label_secret.config(bg="black")
label_secret.config(fg ="white")
label_secret.place(x=72 , y=248 )


text_secret = Text(width= 30 , height= 15)
text_secret.place( x=57, y= 272)


label_master_key = Label(text= "Enter master key")
label_master_key.config(width = 30)
label_master_key.config(bg="black")
label_master_key.config(fg ="white")
label_master_key.place(x= 69, y=521 )

entry_master_key = Entry(width= 30)
entry_master_key.place( x=85 , y=545 )


button_save_enc = Button(text= "Save & Encrypt" , command= save_and_encrypt_notes)
button_save_enc.config(padx= 6 , pady= 6)
button_save_enc.place(x=129 , y= 570)

button_decrypt= Button(text= "Decrypt", command=decrypt_notes)
button_decrypt.config(padx= 5 , pady= 5)
button_decrypt.place(x=148 , y= 609)







mainloop()
