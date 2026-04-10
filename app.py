from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = 'qualquer coisa'


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/resultados')
def resultados():
    calculos = session.get('calculos',[])
    
    return render_template('resultados.html', calculos=calculos, total=len(calculos))


@app.route('/calcular', methods=['GET', 'POST'])
def calcular():


    if request.method =='POST':
        nome = request.form.get('nome', 'nao achei bosta nenhuma')
        peso = request.form.get('peso','0')
        altura = request.form.get('altura','0')
        
        imc = round(float(peso) / (float(altura) ** 2), 2)
        
        if peso <=8:
            classificacao = 'Beberrão'
        
        elif peso >=15:
            classificacao= 'Padrão'
        
        elif peso >=18:
            classificacao= 'Economico'
        
        elif peso <18:
            classificacao= 'Super Economico'

        else:
            classificacao = 'Deu erro na conta'

        flash(f'IMC: {imc} - classificação: {classificacao}' , 'success' )

        # gravar na session
        novo_calculo = {
            'nome' : nome,
            'peso' : peso,
            'altura' : altura,
            'imc' : imc,
            'classificacao' : classificacao
        }
        
        # verificar se existe calculos na session, se nao , cria ele vazio
        if 'calculos' not in session:
            session['calculos'] = []
            
            #Adciona o calculo na session
            session['calculos'].append(novo_calculo)

            session.modified = True #Avisa que a session mudou


        return redirect(url_for('resultados'))

    return render_template('formulario.html')

    



if __name__ == '__main__':
    app.run(debug=True)
