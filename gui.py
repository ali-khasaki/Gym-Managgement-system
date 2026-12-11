import tkinter as tk
from tkinter import ttk, messagebox

from gym import Gym
from models.member import Member
from models.trainer import Trainer

# ---------- الألوان والخطوط (غيّرهم براحتك) ----------
BG = "#f4f5f7"          # خلفية النافذة
DARK = "#22252e"        # الشريط العلوي
ACCENT = "#ff7a1a"      # اللون الرئيسي (برتقاني)
ACCENT_HOVER = "#e56a10"
DANGER = "#d64545"      # زرار الحذف والإلغاء
DANGER_HOVER = "#b83a3a"
ROW_ODD = "#eef0f4"
ROW_EVEN = "#ffffff"
FONT = ("Segoe UI", 10)
FONT_BOLD = ("Segoe UI", 10, "bold")


class GymApp:
    def __init__(self, root, gym):
        self.root = root
        self.gym = gym
        root.title("Gym Management System")
        root.geometry("1000x640")
        root.configure(bg=BG)

        self.setup_style()

        # الشريط العلوي
        header = tk.Frame(root, bg=DARK, height=60)
        header.pack(fill="x")
        tk.Label(header, text="GYM MANAGEMENT SYSTEM", bg=DARK, fg=ACCENT,
                 font=("Segoe UI", 16, "bold")).pack(side="left", padx=20, pady=12)

        tabs = ttk.Notebook(root)
        tabs.pack(fill="both", expand=True, padx=15, pady=15)
        self.members_tab = ttk.Frame(tabs)
        self.trainers_tab = ttk.Frame(tabs)
        tabs.add(self.members_tab, text="  Members  ")
        tabs.add(self.trainers_tab, text="  Trainers  ")

        self.build_members_tab()
        self.build_trainers_tab()

    # ------------------------------------------------------------
    # كل الـ styling في مكان واحد
    # ------------------------------------------------------------
    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")      # theme بيسمح بتغيير الألوان

        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, font=FONT)
        style.configure("TLabelframe", background=BG)
        style.configure("TLabelframe.Label", background=BG, font=FONT_BOLD, foreground=DARK)
        style.configure("TEntry", padding=4)
        style.configure("TCombobox", padding=4)

        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", font=FONT_BOLD, padding=(12, 6))
        style.map("TNotebook.Tab",
                  background=[("selected", ACCENT), ("!selected", "#dcdfe5")],
                  foreground=[("selected", "white"), ("!selected", DARK)])

        # زرار عادي (برتقاني)
        style.configure("Accent.TButton", background=ACCENT, foreground="white",
                        font=FONT_BOLD, padding=(10, 6), borderwidth=0)
        style.map("Accent.TButton", background=[("active", ACCENT_HOVER)])

        # زرار خطر (أحمر) للحذف والإلغاء
        style.configure("Danger.TButton", background=DANGER, foreground="white",
                        font=FONT_BOLD, padding=(10, 6), borderwidth=0)
        style.map("Danger.TButton", background=[("active", DANGER_HOVER)])

        # الجداول
        style.configure("Treeview", font=FONT, rowheight=28,
                        background=ROW_EVEN, fieldbackground=ROW_EVEN)
        style.configure("Treeview.Heading", font=FONT_BOLD, background=DARK,
                        foreground="white", padding=6)
        style.map("Treeview", background=[("selected", ACCENT)],
                  foreground=[("selected", "white")])
        style.map("Treeview.Heading", background=[("active", DARK)])

    # ------------------------------------------------------------
    # helpers
    # ------------------------------------------------------------
    def make_entry(self, parent, label, row, col):
        ttk.Label(parent, text=label).grid(row=row, column=col, padx=8, pady=6, sticky="e")
        entry = ttk.Entry(parent, width=20)
        entry.grid(row=row, column=col + 1, padx=8, pady=6)
        return entry

    def make_table(self, parent, columns):
        frame = ttk.Frame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=(5, 0))
        table = ttk.Treeview(frame, columns=columns, show="headings", height=12)
        for c in columns:
            table.heading(c, text=c)
            table.column(c, width=130, anchor="center")
        scroll = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        table.configure(yscrollcommand=scroll.set)
        table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        # ألوان الصفوف بالتبادل
        table.tag_configure("odd", background=ROW_ODD)
        table.tag_configure("even", background=ROW_EVEN)
        return table

    # ============================ MEMBERS ============================
    def build_members_tab(self):
        form = ttk.LabelFrame(self.members_tab, text=" Member Data ")
        form.pack(fill="x", padx=10, pady=10)

        self.m_id = self.make_entry(form, "ID", 0, 0)
        self.m_name = self.make_entry(form, "Name", 0, 2)
        self.m_age = self.make_entry(form, "Age", 1, 0)
        self.m_phone = self.make_entry(form, "Phone", 1, 2)

        ttk.Label(form, text="Membership").grid(row=2, column=0, padx=8, pady=6, sticky="e")
        self.m_type = ttk.Combobox(form, values=["Basic", "Premium"], width=18, state="readonly")
        self.m_type.current(0)
        self.m_type.grid(row=2, column=1, padx=8, pady=6)

        ttk.Label(form, text="Plan").grid(row=2, column=2, padx=8, pady=6, sticky="e")
        self.m_plan = ttk.Combobox(form, values=list(Gym.PLANS), width=18, state="readonly")
        self.m_plan.current(0)
        self.m_plan.grid(row=2, column=3, padx=8, pady=6)

        buttons = ttk.Frame(self.members_tab)
        buttons.pack(pady=5)
        ttk.Button(buttons, text="Add Member", style="Accent.TButton",
                   command=self.add_member).pack(side="left", padx=4)
        ttk.Button(buttons, text="Subscribe / Renew", style="Accent.TButton",
                   command=self.subscribe).pack(side="left", padx=4)
        ttk.Button(buttons, text="Search by ID", style="Accent.TButton",
                   command=self.search_member).pack(side="left", padx=4)
        ttk.Button(buttons, text="Show All", style="Accent.TButton",
                   command=self.refresh_members).pack(side="left", padx=4)
        ttk.Button(buttons, text="Cancel Subscription", style="Danger.TButton",
                   command=self.cancel_sub).pack(side="left", padx=4)
        ttk.Button(buttons, text="Delete Selected", style="Danger.TButton",
                   command=self.delete_member).pack(side="left", padx=4)

        cols = ("ID", "Name", "Age", "Phone", "Membership", "Subscription")
        self.m_table = self.make_table(self.members_tab, cols)

        self.m_count = ttk.Label(self.members_tab, text="Total members: 0", font=FONT_BOLD)
        self.m_count.pack(anchor="w", padx=12, pady=6)

    def show_members(self, members):
        self.m_table.delete(*self.m_table.get_children())
        for i, m in enumerate(members):
            sub = f"{m.subscription.duration} ({m.subscription.status})" if m.subscription else "-"
            tag = "even" if i % 2 == 0 else "odd"
            self.m_table.insert("", "end", tags=(tag,),
                                values=(m.member_id, m.name, m.age, m.phone, m.membership_type, sub))
        self.m_count.config(text=f"Showing: {len(members)} | Total members: {len(self.gym.view_members())}")

    def refresh_members(self):
        self.show_members(self.gym.view_members())

    def selected_member_id(self):
        selected = self.m_table.selection()
        if not selected:
            raise ValueError("اختار عضو من الجدول الأول")
        return int(self.m_table.item(selected[0])["values"][0])

    def add_member(self):
        try:
            member = Member(self.m_name.get(), int(self.m_age.get()), self.m_phone.get(),
                            int(self.m_id.get()), self.m_type.get())
            self.gym.add_member(member)
            self.refresh_members()
        except ValueError as e:
            messagebox.showerror("خطأ", self.friendly(e))

    def delete_member(self):
        try:
            self.gym.delete_member(self.selected_member_id())
            self.refresh_members()
        except ValueError as e:
            messagebox.showerror("خطأ", str(e))

    def subscribe(self):
        try:
            self.gym.subscribe_member(self.selected_member_id(), self.m_plan.get())
            self.refresh_members()
        except ValueError as e:
            messagebox.showerror("خطأ", str(e))

    def cancel_sub(self):
        try:
            self.gym.cancel_subscription(self.selected_member_id())
            self.refresh_members()
        except ValueError as e:
            messagebox.showerror("خطأ", str(e))

    def search_member(self):
        try:
            member = self.gym.search_member(int(self.m_id.get()))
        except ValueError:
            messagebox.showerror("خطأ", "اكتب ID صحيح في خانة ID")
            return
        if member:
            self.show_members([member])
        else:
            messagebox.showinfo("نتيجة البحث", "العضو مش موجود")

    # ============================ TRAINERS ===========================
    def build_trainers_tab(self):
        form = ttk.LabelFrame(self.trainers_tab, text=" Trainer Data ")
        form.pack(fill="x", padx=10, pady=10)

        self.t_id = self.make_entry(form, "ID", 0, 0)
        self.t_name = self.make_entry(form, "Name", 0, 2)
        self.t_age = self.make_entry(form, "Age", 1, 0)
        self.t_phone = self.make_entry(form, "Phone", 1, 2)
        self.t_spec = self.make_entry(form, "Specialization", 2, 0)
        self.t_salary = self.make_entry(form, "Salary", 2, 2)

        buttons = ttk.Frame(self.trainers_tab)
        buttons.pack(pady=5)
        ttk.Button(buttons, text="Add Trainer", style="Accent.TButton",
                   command=self.add_trainer).pack(side="left", padx=4)
        ttk.Button(buttons, text="Delete Selected", style="Danger.TButton",
                   command=self.delete_trainer).pack(side="left", padx=4)

        cols = ("ID", "Name", "Age", "Phone", "Specialization", "Salary")
        self.t_table = self.make_table(self.trainers_tab, cols)

        self.t_count = ttk.Label(self.trainers_tab, text="Total trainers: 0", font=FONT_BOLD)
        self.t_count.pack(anchor="w", padx=12, pady=6)

    def refresh_trainers(self):
        self.t_table.delete(*self.t_table.get_children())
        trainers = self.gym.view_trainers()
        for i, t in enumerate(trainers):
            tag = "even" if i % 2 == 0 else "odd"
            self.t_table.insert("", "end", tags=(tag,),
                                values=(t.trainer_id, t.name, t.age, t.phone, t.specialization, t.salary))
        self.t_count.config(text=f"Total trainers: {len(trainers)}")

    def add_trainer(self):
        try:
            trainer = Trainer(self.t_name.get(), int(self.t_age.get()), self.t_phone.get(),
                              int(self.t_id.get()), self.t_spec.get(), float(self.t_salary.get()))
            self.gym.add_trainer(trainer)
            self.refresh_trainers()
        except ValueError as e:
            messagebox.showerror("خطأ", self.friendly(e))

    def delete_trainer(self):
        selected = self.t_table.selection()
        if not selected:
            messagebox.showerror("خطأ", "اختار مدرب من الجدول الأول")
            return
        self.gym.delete_trainer(int(self.t_table.item(selected[0])["values"][0]))
        self.refresh_trainers()

    # بيحوّل رسايل بايثون الإنجليزي (لما حد يكتب حروف في خانة رقم) لرسالة مفهومة
    def friendly(self, error):
        text = str(error)
        if "invalid literal" in text or "could not convert" in text:
            return "ID والسن (والمرتب) لازم يكونوا أرقام"
        return text
