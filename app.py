from flask import Flask, Response, render_template, request, redirect, session
import mysql.connector
import random
import string

# =========================
# FLASK APP
# =========================

app = Flask(__name__)

app.secret_key = "steelplant_secret_key"


# =========================
# MYSQL CONNECTION
# =========================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="rootanjali123",
    database="steel_plant"
)

cursor = conn.cursor(
    dictionary=True,
    buffered=True
)


# =========================
# LOGIN PAGE
# =========================

@app.route('/')
def home():

    # FORCE MIXED CAPTCHA

    capital = random.choice(
        string.ascii_uppercase
    )

    small = random.choice(
        string.ascii_lowercase
    )

    number = random.choice(
        string.digits
    )

    extra = ''.join(
        random.choice(
            string.ascii_letters + string.digits
        )
        for i in range(3)
    )

    captcha_list = list(
        capital + small + number + extra
    )

    random.shuffle(captcha_list)

    captcha = ''.join(captcha_list)

    session['captcha'] = captcha


    # RETURN LOGIN PAGE

    return render_template(
        "login.html",
        captcha=captcha
    )


# =========================
# LOGIN VALIDATION
# =========================

@app.route('/login', methods=['POST'])
def validate():

    emp_no = request.form['emp_no']

    password = request.form['password']

    user_captcha = request.form['captcha']


    # CAPTCHA CHECK

    if user_captcha != session['captcha']:

        return """
        <h2 style='color:red;text-align:center;'>
        Invalid Captcha
        </h2>
        """


    # LOGIN CHECK

    sql = """

    SELECT *

    FROM users

    WHERE emp_no=%s

    AND password=%s

    """


    values = (

        emp_no,

        password

    )


    cursor.execute(sql, values)

    user = cursor.fetchone()


    # LOGIN SUCCESS

    if user:

        session['user'] = user['emp_name']

        session['department'] = user['department']

        return redirect('/dashboard')


    # LOGIN FAILED

    else:

        return """

        <h2 style='color:red;text-align:center;'>

        Invalid Employee Number or Password

        </h2>

        """
    
# =========================
# DASHBOARD
# =========================

# =========================
# DASHBOARD
# =========================

@app.route('/dashboard')
def dashboard():

    # =========================
    # ADMIN DETAILS
    # =========================

    admin = None

    show_admin = session.get(
        'show_admin',
        False
    )

    # FETCH ADMIN DATA

    if show_admin:

        user_name = session.get('user')

        cursor.execute("""

        SELECT *

        FROM users

        WHERE emp_name=%s

        """, (user_name,))

        admin = cursor.fetchone()


    # =========================
    # TOTAL DELAYS
    # =========================

    cursor.execute("""
    SELECT COUNT(*) AS total_delays
    FROM delay_data
    """)

    total_delays = cursor.fetchone()['total_delays']


    # =========================
    # MECHANICAL COUNT
    # =========================

    cursor.execute("""
    SELECT COUNT(*) AS mechanical
    FROM delay_data
    WHERE agency='Mechanical'
    """)

    mechanical = cursor.fetchone()['mechanical']


    # =========================
    # ELECTRICAL COUNT
    # =========================

    cursor.execute("""
    SELECT COUNT(*) AS electrical
    FROM delay_data
    WHERE agency='Electrical'
    """)

    electrical = cursor.fetchone()['electrical']


    # =========================
    # RETURN PAGE
    # =========================

    return render_template(

        "dashboard.html",

        total_delays=total_delays,

        mechanical=mechanical,

        electrical=electrical,

        admin=admin,

        show_admin=show_admin
    )
# =========================
# TOGGLE ADMIN DETAILS
# =========================

# =========================
# TOGGLE ADMIN DETAILS
# =========================

@app.route('/toggle_admin')
def toggle_admin():

    # CURRENT STATUS

    current = session.get(
        'show_admin',
        False
    )

    # TOGGLE TRUE/FALSE

    session['show_admin'] = not current

    # RETURN SAME PAGE

    next_page = request.args.get(
        'next',
        '/dashboard'
    )

    return redirect(next_page)
# =========================
# DELAY ENTRY
# =========================

from datetime import datetime

@app.route('/delay_entry', methods=['GET', 'POST'])
def delay_entry():

    # =========================
    # FETCH SHOPS
    # =========================

    cursor.execute("""

    SELECT DISTINCT shop_desc

    FROM equipment_master

    ORDER BY shop_desc

    """)

    shops = cursor.fetchall()


    # =========================
    # SELECTED VALUES
    # =========================

    selected_shop = request.args.get(
        'shop_desc', ''
    )

    selected_equipment = request.args.get(
        'eqpt_code', ''
    )


    # =========================
    # FETCH EQUIPMENT BASED ON SHOP
    # =========================

    equipments = []

    if selected_shop != '':

        cursor.execute("""

        SELECT DISTINCT eqpt_code

        FROM equipment_master

        WHERE shop_desc=%s

        ORDER BY eqpt_code

        """, (selected_shop,))

        equipments = cursor.fetchall()


    # =========================
    # FETCH SUB EQUIPMENT
    # =========================

    subequipments = []

    if selected_equipment != '':

        cursor.execute("""

        SELECT DISTINCT sub_eqpt_code

        FROM equipment_master

        WHERE shop_desc=%s
        AND eqpt_code=%s

        ORDER BY sub_eqpt_code

        """, (

            selected_shop,
            selected_equipment

        ))

        subequipments = cursor.fetchall()


    # =========================
    # SAVE DELAY DATA
    # =========================

    if request.method == 'POST':

        shop_desc = request.form['shop_desc']

        eqpt_code = request.form['eqpt_code']

        sub_eqpt_code = request.form['sub_eqpt_code']

        # STATIC COMBOBOX VALUE
        agency = request.form['agency']

        delay_from = request.form['delay_from']

        delay_upto = request.form['delay_upto']

        delay_reason = request.form['delay_reason']


        sql = """

        INSERT INTO delay_data

        (

            shop_desc,
            eqpt_code,
            sub_eqpt_code,
            agency,
            delay_from,
            delay_upto,
            delay_reason

        )

        VALUES (%s,%s,%s,%s,%s,%s,%s)

        """


        values = (

            shop_desc,
            eqpt_code,
            sub_eqpt_code,
            agency,
            delay_from,
            delay_upto,
            delay_reason

        )


        cursor.execute(sql, values)

        conn.commit()

        return redirect(
     f'/delay_entry?shop_desc={shop_desc}&eqpt_code={eqpt_code}'
     )
    # =========================
    # TODAY COUNT
    # =========================

    cursor.execute("""
    SELECT COUNT(*) AS today_count
    FROM delay_data
    WHERE DATE(delay_from)=CURDATE()
    """)

    result = cursor.fetchone()

    today_count = result['today_count']


    # =========================
    # MONTH COUNT
    # =========================

    cursor.execute("""
    SELECT COUNT(*) AS month_count
    FROM delay_data
    WHERE MONTH(delay_from)=MONTH(CURDATE())
    AND YEAR(delay_from)=YEAR(CURDATE())
    """)

    result = cursor.fetchone()

    month_count = result['month_count']


    # =========================
    # TOTAL COUNT
    # =========================

    cursor.execute("""
    SELECT COUNT(*) AS total_count
    FROM delay_data
    """)

    result = cursor.fetchone()

    total_count = result['total_count']


    # =========================
    # RECENT DATA
    # =========================

    cursor.execute("""
    SELECT
        id,

        DATE_FORMAT(
            delay_from,
            '%d-%m-%Y %H:%i'
        ) AS delay_date,

        shop_desc,

        eqpt_code,

        sub_eqpt_code,

        agency,

        delay_reason

    FROM delay_data

    ORDER BY id DESC

    LIMIT 15
    """)

    recent_data = cursor.fetchall() 
     
    # =========================
    # RETURN PAGE
    # =========================

    return render_template(

        'delay_entry.html',

        shops=shops,

        equipments=equipments,

        subequipments=subequipments,

        recent_data=recent_data,

        today_count=today_count,

        month_count=month_count,

        total_count=total_count,

        selected_shop=selected_shop,

        selected_equipment=selected_equipment

    )

# =========================
# REPORTS PAGE
# =========================

@app.route('/reports')
def reports():

    # =========================
    # VIEW TYPE
    # =========================

    view = request.args.get('view', 'table')

    # =========================
    # FILTER VALUES
    # =========================

    shop = request.args.get('shop', '')

    agency = request.args.get('agency', '')

    from_date = request.args.get('from_date', '')

    to_date = request.args.get('to_date', '')

    # =========================
    # MAIN QUERY
    # =========================

    query = """
    SELECT
    *,
    ROUND(
        TIMESTAMPDIFF(
            MINUTE,
            delay_from,
            delay_upto
        ) / 60,
        2
    ) AS duration
    FROM delay_data
    WHERE 1=1
    """

    values = []

    # =========================
    # SHOP FILTER
    # =========================

    if shop != '':

        query += " AND shop_desc=%s"

        values.append(shop)

    # =========================
    # AGENCY FILTER
    # =========================

    if agency != '':

        query += " AND agency=%s"

        values.append(agency)

    # =========================
    # FROM DATE FILTER
    # =========================

    if from_date != '':

        query += " AND DATE(delay_from) >= %s"

        values.append(from_date)

    # =========================
    # TO DATE FILTER
    # =========================

    if to_date != '':

        query += " AND DATE(delay_upto) <= %s"

        values.append(to_date)

    # =========================
    # ORDER BY
    # =========================

    query += " ORDER BY id DESC"

    # =========================
    # EXECUTE REPORT QUERY
    # =========================

    cursor.execute(query, values)

    reports = cursor.fetchall()

    # =========================
    # TOTAL RECORDS
    # =========================

    total_records = len(reports)

    # =========================
    # TOTAL HOURS
    # =========================

    total_hours = 0

    for row in reports:

        if row['duration']:

            total_hours += float(row['duration'])

    # =========================
    # SHOPS AFFECTED
    # =========================

    unique_shops = set()

    for row in reports:

        unique_shops.add(row['shop_desc'])

    shops = len(unique_shops)

    # =========================
    # MAX DELAY
    # =========================

    max_delay = 0

    for row in reports:

        if row['duration']:

            if float(row['duration']) > max_delay:

                max_delay = float(row['duration'])

    # =========================
    # GRAPH DATA
    # =========================

    cursor.execute("""
SELECT
agency,
COUNT(*) AS total
FROM delay_data
GROUP BY agency
""")
    graph_data = cursor.fetchall()

    # =========================
    # FETCH SHOPS FOR COMBOBOX
    # =========================

    cursor.execute("""
    SELECT DISTINCT shop_desc
    FROM delay_data
    ORDER BY shop_desc
    """)

    shop_list = cursor.fetchall()

    # =========================
# FETCH AGENCIES
# =========================

    cursor.execute("""

    SELECT DISTINCT agency

    FROM delay_data

    WHERE agency IS NOT NULL
    AND agency != ''

    ORDER BY agency

    """)

    agency_list = cursor.fetchall()

    # =========================
    # RENDER PAGE
    # =========================

    return render_template(
        "reports.html",
        reports=reports,
        total_records=total_records,
        total_hours=round(total_hours, 2),
        shops=shops,
        max_delay=round(max_delay, 2),
        graph_data=graph_data,
        view=view,
        shop_list=shop_list,
        agency_list=agency_list
    )

@app.route('/export_csv')
def export_csv():

    cursor.execute("""
    SELECT *
    FROM delay_data
    """)

    data = cursor.fetchall()

    def generate():

        yield 'Date,Shop,Equipment,Sub Equipment,Agency,Reason\n'

        for row in data:

            yield f"{row['delay_from']},{row['shop_desc']},{row['eqpt_code']},{row['sub_eqpt_code']},{row['agency']},{row['delay_reason']}\n"

    return Response(
        generate(),
        mimetype='text/csv',
        headers={
            "Content-Disposition":
            "attachment;filename=delay_report.csv"
        }
    )
# =========================
# USER MANAGEMENT PAGE
# =========================

@app.route('/user_management')
def user_management():

    # REMOVE DUPLICATES USING emp_no

    cursor.execute("""

    SELECT *

    FROM users u1

    WHERE id = (

        SELECT MAX(id)

        FROM users u2

        WHERE u1.emp_no = u2.emp_no

    )

    ORDER BY emp_no ASC

    """)

    users = cursor.fetchall()

    return render_template(
        "user_management.html",
        users=users,
        show_form=False,
        edit_user=None
    )


# =========================
# SHOW ADD USER FORM
# =========================

@app.route('/show_add_user')
def show_add_user():

    cursor.execute("""

    SELECT *

    FROM users u1

    WHERE id = (

        SELECT MAX(id)

        FROM users u2

        WHERE u1.emp_no = u2.emp_no

    )

    ORDER BY emp_no ASC

    """)

    users = cursor.fetchall()

    return render_template(
        "user_management.html",
        users=users,
        show_form=True,
        edit_user=None
    )


# =========================
# ADD USER
# =========================

@app.route('/add_user', methods=['POST'])
def add_user():

    emp_no = request.form['emp_no']

    password = request.form['password']

    emp_name = request.form['emp_name']

    department = request.form['department']

    designation = request.form['designation']

    role = request.form['role']

    status = request.form['status']


    # CHECK DUPLICATE EMPLOYEE

    cursor.execute("""

    SELECT *

    FROM users

    WHERE emp_no=%s

    """, (emp_no,))

    existing_user = cursor.fetchone()


    # IF EXISTS -> RETURN

    if existing_user:

        return """

        <h2 style='color:red;text-align:center;'>

        Employee Number Already Exists

        </h2>

        """


    # INSERT USER

    sql = """

    INSERT INTO users

    (

        emp_no,

        password,

        emp_name,

        department,

        designation,

        role,

        status

    )

    VALUES (%s,%s,%s,%s,%s,%s,%s)

    """


    values = (

        emp_no,

        password,

        emp_name,

        department,

        designation,

        role,

        status

    )


    cursor.execute(sql, values)

    conn.commit()

    return redirect('/user_management')


# =========================
# EDIT USER PAGE
# =========================

@app.route('/edit_user/<int:id>')
def edit_user(id):

    # FETCH USER

    cursor.execute("""

    SELECT *

    FROM users

    WHERE id=%s

    """, (id,))

    edit_user = cursor.fetchone()


    # FETCH ALL USERS

    cursor.execute("""

    SELECT *

    FROM users u1

    WHERE id = (

        SELECT MAX(id)

        FROM users u2

        WHERE u1.emp_no = u2.emp_no

    )

    ORDER BY emp_no ASC

    """)

    users = cursor.fetchall()


    return render_template(

        "user_management.html",

        users=users,

        show_form=True,

        edit_user=edit_user

    )


# =========================
# UPDATE USER
# =========================

@app.route('/update_user/<int:id>', methods=['POST'])
def update_user(id):

    emp_no = request.form['emp_no']

    password = request.form['password']

    emp_name = request.form['emp_name']

    department = request.form['department']

    designation = request.form['designation']

    role = request.form['role']

    status = request.form['status']


    sql = """

    UPDATE users

    SET

        emp_no=%s,

        password=%s,

        emp_name=%s,

        department=%s,

        designation=%s,

        role=%s,

        status=%s

    WHERE id=%s

    """


    values = (

        emp_no,

        password,

        emp_name,

        department,

        designation,

        role,

        status,

        id

    )


    cursor.execute(sql, values)

    conn.commit()

    return redirect('/user_management')


# =========================
# DEACTIVATE USER
# =========================

@app.route('/deactivate_user/<int:id>')
def deactivate_user(id):

    cursor.execute("""

    UPDATE users

    SET status='INACTIVE'

    WHERE id=%s

    """, (id,))

    conn.commit()

    return redirect('/user_management')


# =========================
# ACTIVATE USER
# =========================

@app.route('/activate_user/<int:id>')
def activate_user(id):

    cursor.execute("""

    UPDATE users

    SET status='ACTIVE'

    WHERE id=%s

    """, (id,))

    conn.commit()

    return redirect('/user_management')
# =========================
# ADMIN PROFILE PAGE
# =========================

@app.route('/admin_profile')
def admin_profile():

    # GET LOGGED IN USER DETAILS

    user_name = session.get('user')

    department = session.get('department')

    # FETCH USER DATA

    cursor.execute("""

    SELECT *

    FROM users

    WHERE emp_name=%s

    """, (user_name,))

    admin = cursor.fetchone()

    return render_template(

        'admin_profile.html',

        admin=admin

    )
# =========================
# LOGOUT
# =========================

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


# =========================
# RUN APP
# =========================

if __name__ == '__main__':

    app.run(debug=True)
