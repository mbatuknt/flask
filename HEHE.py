from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    "Elon Musk, sosyal ağların içeriği görüntülemek için mümkün olduğunca fazla zaman harcamamız için bizi platformun içinde tutmak üzere tasarlandığını iddia ediyor.",
    "2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası akıllı telefonlarına bağımlı olduğunu düşünüyor.",
    "Sosyal ağların olumlu ve olumsuz yanları var ve bu platformları kullanırken her ikisinin de farkında olmalıyız.",
    "Teknoloji bağımlılığı çalışması, modern bilimsel araştırmanın en alakalı alanlarından biridir."
]

yazi_tura = ["yazı", "tura"]


@app.route("/")
def index():
    return '''
        <h1>MERHABA! Bu sayfada, teknolojik bağımlılıklar hakkında birkaç ilginç gerçeği öğrenebilirsiniz!</h1>
        <a href="/oyun">Yazı Tura Oyna</a><br>
        <a href="/rastgele_gercek">Rastgele Gerçek</a>
    '''


@app.route("/oyun")
def oyun():
    return '''
        <h2>Yazı Tura Oynamak İçin Tıklayın:</h2>
        <a href="/oynayın">At!</a>
    '''


@app.route("/oynayın")
def yazi_tura_at():
    return f'<p>{random.choice(yazi_tura)}</p><a href="/oyun">Tekrar Oyna</a>'


@app.route("/rastgele_gercek")
def rastgele_gercek():
    return f'<p>{random.choice(facts_list)}</p><a href="/">Geri Dön</a>'


if __name__ == "__main__":
    app.run(debug=True)