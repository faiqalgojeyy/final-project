from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = [
    {"nama":"Daffa", "nilai":95},
    {"nama":"Aqil", "nilai":90},
    {"nama":"Ghazi", "nilai":95},
    {"nama":"Naim", "nilai":85},
    {"nama":"Al", "nilai":90},
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about me.html')

@app.route('/project')
def project():
    return render_template('project.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/student-tracker', methods=['GET', 'POST'])
def student_tracker():
    error = None
    if request.method == 'POST' :
        nama = request.form.get('nama', '').strip()
        nilai = request.form.get('nilai', '').strip()
        if not nama:
            error = "Nama harus diisi"
        if not nilai:
            error = "Nilai harus diisi"
        else:
            nilai = int(nilai)
            if nilai < 0 or nilai >100:
                error = "Nilai harus antara 0-100"
            else:
                students.append({
                    "nama": nama,
                    "nilai": nilai
                })
    avg = (
        sum(s['nilai'] for s in students)/len(students)
        if students else 0
    )
    return render_template(
        'student_tracker.html',
        students=students,
        avg=avg,
        error=error
    )

transactions = [
    {"type": "masuk", "desc": "Gaji", "amount": 5000000},
    {"type": "keluar", "desc": "Jajan", "amount": 100000},
]

@app.route('/finance', methods=['GET', 'POST'])
def finance():
    error = None
    if request.method == 'POST':
        tipe = request.form.get('type')
        desc = request.form.get('desc').strip()
        amount_text = request.form.get('amount', '').strip()
        if not desc:
            error = "Deskripsi harus diisi!"
        elif not amount_text:
            error = "Jumlah harus diisi!"
        else:
            amount = int(amount_text)
            if amount <= 0:
                error = "Jumlah harus lebih dari 0"
            else:
                transactions.append({
                    "type": tipe,
                    "desc": desc,
                    "amount": amount
                })
    saldo = sum(
        t['amount'] if t['type'] == 'masuk' else -t['amount']
        for t in transactions
    )
    total_in = sum(
        t['amount']
        for t in transactions
        if t['type'] == 'masuk'
    )
    total_out = sum(
            t['amount']
            for t in transactions
            if t['type'] == 'keluar'
    )
    return render_template(
        'finance.html',
        transactions= transactions,
        saldo= saldo,
        total_in = total_in,
        total_out = total_out,
        error = error
    )

from flask import redirect
@app.route('/hapus/<int:index>')
def hapus(index):
    if 0 <= index < len(transactions):
        del transactions[index]
        
    return redirect('/finance')

sirkulasi_list = []

@app.route('/sirkulasi', methods=['GET', 'POST'])
def sirkulasi():
    error = None
    if request.method == 'POST':
        nama = request.form.get('nama', '').strip()
        judul = request.form.get('judul', '').strip()
        if not nama or not judul:
            error = "Nama dan judul harus diisi!"
        else:
            sirkulasi_list.append({
                "nama": nama,
                "judul": judul
            })
            return redirect(url_for('sirkulasi'))
    return render_template('sirkulasi.html',
                            sirkulasi_list= sirkulasi_list,
                            error = error)

@app.route('/sirkulasi/kembali/<int:index>')
def sirkulasi_kembali(index):
    if 0 <= index < len(sirkulasi_list):
        sirkulasi_list.pop(index)
    return redirect(url_for('sirkulasi'))

if __name__ == '__main__':
    app.run(debug=True)