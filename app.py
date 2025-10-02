from tkinter import *
from tkinter import messagebox
from mydb import Database
from myapi import API

class NLPApp:
    def __init__(self):
        self.dbo = Database()
        self.apio = API()
        self.root = Tk()
        self.root.title("NLP Application")
        self.root.geometry("600x600")
        self.root.configure(bg="#f0f0f0")
        self.root.iconbitmap("resources/favicon.ico")
        self.login_gui()
        self.root.mainloop()
    
    def login_gui(self):
        self.clear()
        heading = Label(self.root,text="NLP Application",bg="#f0f0f0",fg="#333")
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana',24,'bold'))

        label1 = Label(self.root,text="Enter Email",bg="#f0f0f0",fg="#333")
        label1.pack(pady=(10,5))
        self.email_input = Entry(self.root,width=40)
        self.email_input.pack(pady=(5,10),ipady=3)

        label2 = Label(self.root,text="Enter Password",bg="#f0f0f0",fg="#333")
        label2.pack(pady=(10,5))
        self.pass_input = Entry(self.root,width=40,show="*")
        self.pass_input.pack(pady=(5,10),ipady=3)

        login_btn = Button(self.root,text="Login",bg="#92A944",fg="white",width=20,command=self.perform_login)
        login_btn.pack(pady=(20,10),ipady=5,ipadx=10)

        label2 = Label(self.root,text="Not a member?",bg="#f0f0f0",fg="#333")
        label2.pack(pady=(10,5))

        redirect_btn = Button(self.root,text="Register",bg="#92A944",fg="white",width=20,command=self.register_gui)
        redirect_btn.pack(pady=(5,5),ipady=5,ipadx=10)



    def register_gui(self):
        self.clear()

        heading = Label(self.root,text="Register",bg="#f0f0f0",fg="#333")
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana',24,'bold'))

        label1 = Label(self.root,text="Enter Name",bg="#f0f0f0",fg="#333")
        label1.pack(pady=(10,5))
        self.name_input = Entry(self.root,width=40)
        self.name_input.pack(pady=(5,10),ipady=3)

        label1 = Label(self.root,text="Enter Email",bg="#f0f0f0",fg="#333")
        label1.pack(pady=(10,5))
        self.email_input = Entry(self.root,width=40)
        self.email_input.pack(pady=(5,10),ipady=3)

        label2 = Label(self.root,text="Enter Password",bg="#f0f0f0",fg="#333")
        label2.pack(pady=(10,5))
        self.pass_input = Entry(self.root,width=40,show="*")
        self.pass_input.pack(pady=(5,10),ipady=3)

        register_btn = Button(self.root,text="Register",bg="#92A944",fg="white",width=20,command=self.perform_registration)
        register_btn.pack(pady=(20,10),ipady=5,ipadx=10)

        label2 = Label(self.root,text="Already a member?",bg="#f0f0f0",fg="#333")
        label2.pack(pady=(10,5))

        redirect_btn = Button(self.root,text="Login",bg="#92A944",fg="white",width=20,command=self.login_gui)
        redirect_btn.pack(pady=(5,5),ipady=5,ipadx=10)

    def clear(self):
        for widget in self.root.pack_slaves():
            widget.destroy()


    def perform_registration(self):
        #fetch data from the gui
        name = self.name_input.get()
        email = self.email_input.get()
        password = self.pass_input.get()

        response = self.dbo.add_data(name,email,password)
        if response == 1:
            messagebox.showinfo("Success","User Registered Successfully")
            self.login_gui()
        else:
            messagebox.showerror("Error","Email already exists")

    def perform_login(self):
        email = self.email_input.get()
        password = self.pass_input.get()

        response = self.dbo.validate_user(email,password)
        if response == 1:
            messagebox.showinfo("Success","Login Successful")
            self.home_gui()
        else:
            messagebox.showerror("Error","Incorrect Email/Password")

    def home_gui(self):
        self.clear()
        heading = Label(self.root,text="Welcome to NLP Application",bg="#f0f0f0",fg="#333")
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana',24,'bold'))

        sentiment_btn = Button(self.root,text="Sentiment Analysis",bg="#509ACF",fg="white",width=20,height=3,command=self.sentiment_gui)
        sentiment_btn.pack(pady=(10,10),ipady=5,ipadx=10)

        ner_btn = Button(self.root,text="Named Entity Recognition",bg="#509ACF",fg="white",width=20,height=3,command=self.ner_gui)
        ner_btn.pack(pady=(10,10),ipady=5,ipadx=10)

        emotion_btn = Button(self.root,text="Emotion Detection",bg="#509ACF",fg="white",width=20,height=3,command=self.emotion_gui)
        emotion_btn.pack(pady=(10,10),ipady=5,ipadx=10)

        logout_btn = Button(self.root,text="Logout",bg="#92A944",fg="white",width=15,command=self.login_gui)
        logout_btn.pack(pady=(30,10),ipady=5,ipadx=10)

    def sentiment_gui(self):
        self.clear()
        heading = Label(self.root,text="Sentiment Analysis",bg="#f0f0f0",fg="#333")
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana',24,'bold'))

        label1 = Label(self.root,text="Enter Text",bg="#f0f0f0",fg="#333")
        label1.pack(pady=(10,5))
        self.text_input = Text(self.root,width=60,height=10)
        self.text_input.pack(pady=(5,10))

        analyze_btn = Button(self.root,text="Analyze",bg="#92A944",fg="white",width=20,command=self.perform_sentiment_analysis)
        analyze_btn.pack(pady=(20,10),ipady=5,ipadx=10)

        self.result_label = Label(self.root,text="",bg="#f0f0f0",fg="#333")
        self.result_label.pack(pady=(20,10))
        self.result_label.configure(font=('verdana',16,'bold'))

        back_btn = Button(self.root,text="Back",bg="#92A944",fg="white",width=15,command=self.home_gui)
        back_btn.pack(pady=(30,10),ipady=5,ipadx=10)

    def perform_sentiment_analysis(self):
        text = self.text_input.get("1.0",END)

        txt = ""
        result = self.apio.sentiment_analysis(text)
        for i in result['sentiment']:
            txt = txt + i + '->' + str(result['sentiment'][i]) + '\n'

        self.result_label['text'] = txt

    def ner_gui(self):
        self.clear()
        heading = Label(self.root,text="Named Entity Recognition",bg="#f0f0f0",fg="#333")
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana',24,'bold'))

        label1 = Label(self.root,text="Enter Text",bg="#f0f0f0",fg="#333")
        label1.pack(pady=(10,5))
        self.text_input = Text(self.root,width=60,height=10)
        self.text_input.pack(pady=(5,10))

        analyze_btn = Button(self.root,text="Analyze",bg="#92A944",fg="white",width=20,command=self.perform_ner)
        analyze_btn.pack(pady=(20,10),ipady=5,ipadx=10)

        self.result_label = Label(self.root,text="",bg="#f0f0f0",fg="#333")
        self.result_label.pack(pady=(20,10))
        self.result_label.configure(font=('verdana',16,'bold'))

        back_btn = Button(self.root,text="Back",bg="#92A944",fg="white",width=15,command=self.home_gui)
        back_btn.pack(pady=(30,10),ipady=5,ipadx=10)
    
    def perform_ner(self):
        text = self.text_input.get("1.0",END)

        txt = ""
        result = self.apio.ner(text)
        for i in result['entities']:
            txt = txt + i['text'] + '->' + i['type'] + '\n'

        self.result_label['text'] = txt

    def emotion_gui(self):
        self.clear()
        heading = Label(self.root,text="Emotion Detection",bg="#f0f0f0",fg="#333")
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana',24,'bold'))

        label1 = Label(self.root,text="Enter Text",bg="#f0f0f0",fg="#333")
        label1.pack(pady=(10,5))
        self.text_input = Text(self.root,width=60,height=10)
        self.text_input.pack(pady=(5,10))

        analyze_btn = Button(self.root,text="Analyze",bg="#92A944",fg="white",width=20,command=self.perform_emotion_detection)
        analyze_btn.pack(pady=(20,10),ipady=5,ipadx=10)

        self.result_label = Label(self.root,text="",bg="#f0f0f0",fg="#333")
        self.result_label.pack(pady=(20,10))
        self.result_label.configure(font=('verdana',16,'bold'))

        back_btn = Button(self.root,text="Back",bg="#92A944",fg="white",width=15,command=self.home_gui)
        back_btn.pack(pady=(30,10),ipady=5,ipadx=10)
    
    def perform_emotion_detection(self):
        text = self.text_input.get("1.0",END)

        txt = ""
        result = self.apio.emotion_detection(text)
        for i in result['emotion']:
            txt = txt + i + '->' + str(result['emotion'][i]) + '\n'

        self.result_label['text'] = txt

nlp = NLPApp()