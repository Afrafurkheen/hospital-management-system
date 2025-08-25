from tkinter import BOTH, BOTTOM, END, RIDGE, RIGHT, TOP, W, X, Y, Button, Entry, Frame, Label, LabelFrame, StringVar, Text, Tk, ttk
import mysql.connector
from tkinter import messagebox
from tkinter import *

class Hospital:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")

        self.Nameoftablets = StringVar()
        self.ref = StringVar()
        self.Dose = StringVar()
        self.NoOfTablets = StringVar()
        self.Issuedate = StringVar()
        self.Expdate = StringVar()
        self.DailyDose = StringVar()
        self.Effect = StringVar()
        self.PatientId = StringVar()
        self.nhsnumber = StringVar()
        self.PatientName = StringVar()
        self.DateOfBirth = StringVar()
        self.PatientAddress = StringVar()
        self.Bloodpressure = StringVar()

        # title label
        lbltitle = Label(self.root, bd=20, relief=RIDGE, text="HOSPITAL MANAGEMENT SYSTEM", fg="red", bg="white", font=("times new roman", 50, "bold"))
        lbltitle.pack(side=TOP, fill="x")

        # dataframe
        Dataframe = Frame(self.root, bd=20, relief=RIDGE)
        Dataframe.place(x=0, y=130, width=1530, height=400)

        DataframeLeft = LabelFrame(Dataframe, bd=10, relief=RIDGE, padx=10,
                                   font=("times new roman", 12, "bold"), text="Patient Information")
        DataframeLeft.place(x=0, y=5, width=980, height=350)

        DataframeRight = LabelFrame(Dataframe, bd=10, relief=RIDGE, padx=10,
                                    font=("times new roman", 12, "bold"), text="Prescription")
        DataframeRight.place(x=990, y=5, width=460, height=350)

        # button frame
        Buttonframe = Frame(self.root, bd=20, relief=RIDGE)
        Buttonframe.place(x=0, y=530, width=1530, height=70)

        # details frame
        Detailsframe = Frame(self.root, bd=20, relief=RIDGE)
        Detailsframe.place(x=0, y=600, width=1530, height=190)

        # dataframe left
        lblNameTablet = Label(DataframeLeft, text="Names of Tablet", font=("arial", 13, "bold"), padx=2, pady=6)
        lblNameTablet.grid(row=0, column=0, sticky=W)

        comNametablet = ttk.Combobox(DataframeLeft, textvariable=self.Nameoftablets, state="readonly",
                                     font=("arial", 12, "bold"), width=33)
        comNametablet["values"] = ("Dolo", "Corona Vaccine", "Dart", "Nicip", "Rantac", "Paracetamol")
        comNametablet.current(0)
        comNametablet.grid(row=0, column=1)

        lblref = Label(DataframeLeft, font=("arial", 12, "bold"), text="Reference No:", padx=2)
        lblref.grid(row=1, column=0, sticky=W)
        txtref = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.ref, width=35)
        txtref.grid(row=1, column=1)

        lblDose = Label(DataframeLeft, font=("arial", 12, "bold"), text="Dose:", padx=2, pady=4)
        lblDose.grid(row=2, column=0, sticky=W)
        txtDose = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.Dose, width=35)
        txtDose.grid(row=2, column=1)

        lblNoOftablets = Label(DataframeLeft, font=("arial", 12, "bold"), text="No Of Tablets:", padx=2, pady=6)
        lblNoOftablets.grid(row=3, column=0, sticky=W)
        txtNoOftablets = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.NoOfTablets, width=35)
        txtNoOftablets.grid(row=3, column=1)

        lblissueDate = Label(DataframeLeft, font=("arial", 12, "bold"), text="Issue Date:", padx=2, pady=6)
        lblissueDate.grid(row=4, column=0, sticky=W)
        txtissueDate = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.Issuedate, width=35)
        txtissueDate.grid(row=4, column=1)

        lbExpDate = Label(DataframeLeft, font=("arial", 12, "bold"), text="Exp Date:", padx=2, pady=6)
        lbExpDate.grid(row=5, column=0, sticky=W)
        txtExpDate = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.Expdate, width=35)
        txtExpDate.grid(row=5, column=1)

        lblDailyDose = Label(DataframeLeft, font=("arial", 12, "bold"), text="Daily Dose:", padx=2, pady=4)
        lblDailyDose.grid(row=6, column=0, sticky=W)
        txtDailyDose = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.DailyDose, width=35)
        txtDailyDose.grid(row=6, column=1)

        lblEffect = Label(DataframeLeft, font=("arial", 12, "bold"), text="Effect:", padx=2, pady=6)
        lblEffect.grid(row=7, column=0, sticky=W)
        txtEffect = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.Effect, width=35)
        txtEffect.grid(row=7, column=1)

        lblBloodPressure = Label(DataframeLeft, font=("arial", 12, "bold"), text="Blood Pressure:", padx=2, pady=4)
        lblBloodPressure.grid(row=0, column=2, sticky=W)
        txtBloodPressure = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.Bloodpressure, width=35)
        txtBloodPressure.grid(row=0, column=3)

        lblPatientID = Label(DataframeLeft, font=("arial", 12, "bold"), text="Patient ID:", padx=2, pady=6)
        lblPatientID.grid(row=1, column=2, sticky=W)
        txtPatientID = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.PatientId, width=35)
        txtPatientID.grid(row=1, column=3)

        lblNHSno = Label(DataframeLeft, font=("arial", 12, "bold"), text="NHS No:", padx=2, pady=4)
        lblNHSno.grid(row=2, column=2, sticky=W)
        txtNHSno = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.nhsnumber, width=35)
        txtNHSno.grid(row=2, column=3)

        lblPatientname = Label(DataframeLeft, font=("arial", 12, "bold"), text="Patient Name:", padx=2, pady=6)
        lblPatientname.grid(row=3, column=2, sticky=W)
        txtPatientname = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.PatientName, width=35)
        txtPatientname.grid(row=3, column=3)

        lblDateOfBirth = Label(DataframeLeft, font=("arial", 12, "bold"), text="Date Of Birth:", padx=2, pady=4)
        lblDateOfBirth.grid(row=4, column=2, sticky=W)
        txtDateOfBirth = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.DateOfBirth, width=35)
        txtDateOfBirth.grid(row=4, column=3)

        lblPatientAddress = Label(DataframeLeft, font=("arial", 12, "bold"), text="Patient Address:", padx=2, pady=6)
        lblPatientAddress.grid(row=5, column=2, sticky=W)
        txtPatientAddress = Entry(DataframeLeft, font=("arial", 13, "bold"), textvariable=self.PatientAddress, width=35)
        txtPatientAddress.grid(row=5, column=3)

        # dataframe right
        self.txtPrescription = Text(DataframeRight, font=("arial", 12, "bold"), width=45, height=16, padx=2, pady=6)
        self.txtPrescription.grid(row=0, column=0)

        # buttons
        btnPrescription = Button(Buttonframe, text="Prescription", bg="green", fg="white", font=("arial", 12, "bold"), width=23,command=self.iPrescription)
        btnPrescription.grid(row=0, column=0)

        btnPrescriptionData = Button(Buttonframe, text="Prescription Data", bg="green", fg="white", font=("arial", 12, "bold"), width=23, command=self.iPrescriptionData)
        btnPrescriptionData.grid(row=0, column=1)

        btnUpdate = Button(Buttonframe, text="Update", bg="green", fg="white", font=("arial", 12, "bold"), width=23,command=self.Update)
        btnUpdate.grid(row=0, column=2)

        btnDelete = Button(Buttonframe, text="Delete", bg="green", fg="white", font=("arial", 12, "bold"), width=23,command=self.idelete)
        btnDelete.grid(row=0, column=3)

        btnClear = Button(Buttonframe, text="Clear", bg="green", fg="white", font=("arial", 12, "bold"), width=23,command=self.clear)
        btnClear.grid(row=0, column=4)

        btnExit = Button(Buttonframe, text="Exit", bg="green", fg="white", font=("arial", 12, "bold"), width=23,command=self.iExit)
        btnExit.grid(row=0, column=5)

        # table
        # scroll bar
        scroll_x = ttk.Scrollbar(Detailsframe, orient="horizontal")
        scroll_y = ttk.Scrollbar(Detailsframe, orient="vertical")
        self.hospital_table = ttk.Treeview(Detailsframe, column=("nameoftablets", "ref", "dose", "nooftablets", "issuedate", "expdate", "dailydose", "nhsnumber", "pname", "dob", "address",), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x = ttk.Scrollbar(command=self.hospital_table.xview)
        scroll_y = ttk.Scrollbar(command=self.hospital_table.yview)

        self.hospital_table.heading("nameoftablets", text="Name of Tablets")
        self.hospital_table.heading("ref", text="Reference No")
        self.hospital_table.heading("dose", text="Dose")
        self.hospital_table.heading("nooftablets", text="No Of Tablets")
        self.hospital_table.heading("issuedate", text="Issue Date")
        self.hospital_table.heading("expdate", text="Exp Date")
        self.hospital_table.heading("dailydose", text="Daily Dose")
        self.hospital_table.heading("nhsnumber", text="NHS Number")
        self.hospital_table.heading("pname", text="Patient Name")
        self.hospital_table.heading("dob", text="Date Of Birth")
        self.hospital_table.heading("address", text="Patient Address")

        self.hospital_table["show"] = "headings"

        self.hospital_table.column("nameoftablets", width=100)
        self.hospital_table.column("ref", width=100)
        self.hospital_table.column("dose", width=100)
        self.hospital_table.column("nooftablets", width=100)
        self.hospital_table.column("issuedate", width=100)
        self.hospital_table.column("expdate", width=100)
        self.hospital_table.column("dailydose", width=100)
        self.hospital_table.column("nhsnumber", width=100)
        self.hospital_table.column("pname", width=100)
        self.hospital_table.column("dob", width=100)
        self.hospital_table.column("address", width=100)

        self.hospital_table.pack(fill=BOTH, expand=1)
        self.hospital_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fatch_data()

    # functionality description
    def iPrescriptionData(self):
        if self.Nameoftablets.get() == "" or self.ref.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="tajafra786", database="hospitalmanagement")
            my_cursor = conn.cursor()
            my_cursor.execute("INSERT INTO hospital (Nameoftablets, ref, Dose, NoOfTablets, Issuedate, Expdate, DailyDose, nhsnumber, PatientName, DateOfBirth, PatientAddress) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)", (
                self.Nameoftablets.get(),
                self.ref.get(),
                self.Dose.get(),
                self.NoOfTablets.get(),
                self.Issuedate.get(),
                self.Expdate.get(),
                self.DailyDose.get(),
                self.nhsnumber.get(),
                self.PatientName.get(),
                self.DateOfBirth.get(),
                self.PatientAddress.get()
            ))
            conn.commit()
            self.fatch_data()
            conn.close()
            messagebox.showinfo("Success", "Record has been inserted")

    def Update(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="tajafra786", database="hospitalmanagement")
        my_cursor = conn.cursor()
        my_cursor.execute("update hospital set Nameoftablets=%s,Dose=%s,NoOfTablets=%s,Issuedate=%s,Expdate=%s,DailyDose=%s,nhsnumber=%s,PatientName=%s,DateOfBirth=%s,PatientAddress=%s where ref=%s",(
                                                                                                 
                self.Nameoftablets.get(),
                self.Dose.get(),
                self.NoOfTablets.get(),
                self.Issuedate.get(),
                self.Expdate.get(),
                self.DailyDose.get(),
                self.nhsnumber.get(),
                self.PatientName.get(),
                self.DateOfBirth.get(),
                self.PatientAddress.get(),
                self.ref.get()
        ))
        conn.commit()
        self.fatch_data()
        conn.close()
        messagebox.showinfo("Update", "Record has been updated")
                                                                                                                                                                               
    def fatch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="tajafra786", database="hospitalmanagement")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT * FROM hospital")
        rows = my_cursor.fetchall()
        if len(rows) != 0:
            self.hospital_table.delete(*self.hospital_table.get_children())
            for i in rows:
                self.hospital_table.insert("", END, values=i)
            conn.commit()
        conn.close()

    def get_cursor(self,event=""):
        cursor_row=self.hospital_table.focus()
        content=self.hospital_table.item(cursor_row)
        row=content["values"]
        if row:
            self.Nameoftablets.set(row[0])
            self.ref.set(row[1])
            self.Dose.set(row[2])
            self.NoOfTablets.set(row[3])
            self.Issuedate.set(row[4])
            self.Expdate.set(row[5])
            self.DailyDose.set(row[6])
            self.nhsnumber.set(row[7])
            self.PatientName.set(row[8])
            self.DateOfBirth.set(row[9])
            self.PatientAddress.set(row[10])

    def iPrescription(self):
        self.txtPrescription.insert(END,"Name of tablets:\t\t\t"+self.Nameoftablets.get()+"\n")
        self.txtPrescription.insert(END,"Reference No:\t\t\t"+self.ref.get()+"\n")
        self.txtPrescription.insert(END,"Dose:\t\t\t"+self.Dose.get()+"\n")
        self.txtPrescription.insert(END,"No Of Tablets:\t\t\t"+self.NoOfTablets.get()+"\n")
        self.txtPrescription.insert(END,"Issue Date:\t\t\t"+self.Issuedate.get()+"\n")
        self.txtPrescription.insert(END,"Exp Date:\t\t\t"+self.Expdate.get()+"\n")
        self.txtPrescription.insert(END,"Daily Dose:\t\t\t"+self.DailyDose.get()+"\n")
        self.txtPrescription.insert(END,"Effect:\t\t\t"+self.Effect.get()+"\n")
        self.txtPrescription.insert(END,"Blood pressure:\t\t\t"+self.Bloodpressure.get()+"\n")
        self.txtPrescription.insert(END,"Patient ID:\t\t\t"+self.PatientId.get()+"\n")
        self.txtPrescription.insert(END,"NHS No:\t\t\t"+self.nhsnumber.get()+"\n")
        self.txtPrescription.insert(END,"Patient Name:\t\t\t"+self.PatientName.get()+"\n")

    def idelete(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="tajafra786", database="hospitalmanagement")
        my_cursor = conn.cursor()
        query="delete from hospital where ref=%s"
        value=(self.ref.get(),)
        my_cursor.execute(query,value)

        conn.commit()
        conn.close()
        self.fatch_data()
        messagebox.showinfo("Delete","Deleted Successfully")
   
    def clear(self):
        self.Nameoftablets.set("")
        self.ref.set("")
        self.Dose.set("")
        self.NoOfTablets.set("")
        self.Issuedate.set("")
        self.Expdate.set("")
        self.DailyDose.set("")
        self.Effect.set("")
        self.Bloodpressure.set("")
        self.PatientId.set("")
        self.nhsnumber.set("")
        self.PatientName.set("")
        self.DateOfBirth.set("")
        self.PatientAddress.set("")
        self.txtPrescription.delete("1.0",END)

    def iExit(self):
        iExit=messagebox.askyesno("Hospital management system","Confirm you want to exit")
        if iExit>0:
            root.destroy()
            return        




# Create the root Tkinter window
root = Tk()

# Instantiate the Hospital class with the root window
ob = Hospital(root)

# Start the Tkinter main loop
root.mainloop()