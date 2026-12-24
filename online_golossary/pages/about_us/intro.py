import teem_list
from browser import document

main = document.querySelector('.main')

def cards_fill(list):
    s = ''
    for i in list:
        s += f'''
                <div class="card">
                    <div class="photo"><img src="../../assets/teem_foto/{i['id']}.jpg" alt="foto"></div>
                    <div class="info">
                        <span class="name">{i['name']}</span>
                        <span class="intro">{i['contribution']}</span>
                    </div>
                </div>'''
    main.html = s

cards_fill(teem_list.teem_list)