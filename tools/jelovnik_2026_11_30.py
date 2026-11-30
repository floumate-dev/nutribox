"""Nutribox menu 30.11. to 20.12.2026, transcribed from Vuksan's PDF
(Nutribox_jelovnik_30.11-20.12.2026.pdf, 27.11.2026). Writes jelovnik/jelovnik-2026-11-30.json.

    python3 tools/jelovnik_2026_11_30.py

The PDF has dish names only (no kcal or macros). Rules from the PDF applied here:
- Fish and Vegetarijanski get the Balance snack (uz proteinski šejk).
- Vegan gets the Posno snack (Balance snack when it is posno, otherwise Posno's own).
- Vegetarijanski and Vegan share lunch and dinner; breakfast differs; dinner on 4.12. differs.
- "(kao Balance)" in the Posno menu means the same dish as Balance that day.
- "(posno)" on a Balance snack marks it as posno.
"""
import datetime
import json
from pathlib import Path

repo = Path(__file__).resolve().parent.parent
P = '(posno)'

# Balance: doručak, užina, ručak, večera; užina sa (posno) je posna
BALANCE = [
    # 1. nedelja
    ["Kukuruzna pita sa musom od jaja i salatom", "Chia puding sa kokosom i kakaom", "Svinjski gulaš", "Piletina na mediteranskom kus kusu sa čimičurijem"],
    ["Wrap sa musom od jaja i salatom", "Ovsena kaša sa kikiriki puterom i kokosom", "Juneće ćufte na pireu od tikvice i praziluka sa heljdom", "Lak kare na basmati pirinču sa povrćem u soja sosu"],
    ["Ovsena kaša sa jabukom, cimetom i orasima, uz grčki jogurt", "Raw kocka od šargarepe sa kremom od indijskog oraha " + P, "Brancin sa sosom od limuna i kapara, uz pire od brokolija i kinou", "Falafel sa kus kusom, pečenom cveklom i tahini dipom"],
    ["Tortilja sa kajganom, ćurećom šunkom, salatom i začinjenim majonezom", "Kolač od jabuke i cimeta sa vanila kremom", "Svinjski file sa sosom od senfa i meda, uz pire od bundeve i orzo sa spanaćem", "Junetina na kineski način sa brokolijem, paprikom i jasmin pirinčem"],
    ["Bejgl sa musom od lososa, kuvanim jajetom i rukolom", "Posni čokoladni mafin sa kremom od kikiriki putera " + P, "Orada sa zelenim sosom od začinskog bilja, uz pire od krompira i pečenu šargarepu", "Halumi sa bulgurom, pečenom bundevom, narom i jogurt dipom od mente"],
    ["Ovsena pita sa tikvicama i šargarepom, mus od sira i pileća šunka", "Raw brownie sa orasima i kremom od maline " + P, "Ćureći medaljoni sa sosom od šumskih pečuraka, uz pire od batata i basmati pirinač", "Heljdine nudle sa svinjetinom, kineskim kupusom i susamom"],
    ["Fritata sa batatom i brokolijem, uz ćureću šunku i zelenu salatu", "Posni mafin od banane i ovsa sa kakao kremom " + P, "Juneći stroganov sa pireom od krompira", "Piletina sa limunom i origanom, kinoa sa povrćem i caciki"],
    # 2. nedelja
    ["Kajgana sa musom od sira, spanaćem i hlebom od kiselog testa", "Raw kocka od kakaa i lešnika " + P, "Svinjska krmenadla sa demiglas sosom, uz pire od krompira i pečenu šargarepu", "Tortilja sa junetinom na meksički način, kukuruzom i salsom od paradajza"],
    ["Tramezzino sa salatom od jaja, krastavcem i svinjskom šunkom", "Ovseni kolač sa jabukom i kremom od vanile", "Ćureći paprikaš sa pireom od krompira", "Piletina na marokanski način sa kus kusom, pečenom šargarepom i jogurt dipom sa mentom"],
    ["Kukuruzna pita sa prazilukom, mus od lososa i kuvano jaje", "Posni chia puding sa kakaom i višnjom " + P, "Losos sa sosom od pomorandže, uz pire od celera i jasmin pirinač", "Činija sa hrskavom leblebijom, bulgurom, pečenim povrćem i tahini dipom"],
    ["Ovsena kaša sa bananom, kikiriki puterom i grčkim jogurtom", "Banana bread sa kremom od lešnika i kakaa " + P, "Pileći file u sosu od paradajza i bosiljka, uz pire od karfiola i orzo", "Svinjetina na kineski način sa pirinčanim nudlama, paprikom i susamom"],
    ["Fritata sa krompirom i tikvicama, mus od lososa i zelena salata", "Posni brownie od urmi sa kremom od kokosa " + P, "Pastrmka sa sosom od limuna, uz pire od batata i integralni pirinač", "Oslić u začinskom bilju sa kinoom, pečenim povrćem i salsom od paradajza"],
    ["Bejgl sa salatom od jaja, ćurećom šunkom i krastavcem", "Posni mafin od kakaa i višnje sa kremom od kokosa " + P, "Juneći gulaš sa pireom od krompira", "Tortilja sa pilećim girosom, krastavcem i caciki dipom"],
    ["Tortilja sa salatom od jaja, pilećom šunkom i zelenom salatom", "Kolač od bundeve i cimeta sa kremom od urmi " + P, "Ćureći file sa sosom od majkine dušice i limuna, uz pire od bundeve i bulgur", "Činija sa svinjskim filetom, basmati pirinčem, brokolijem i dipom od senfa i meda"],
    # 3. nedelja
    ["Ovsena pita sa brokolijem, mus od sira i ćureća šunka", "Raw čizkejk od indijskog oraha sa borovnicama " + P, "Junetina u sosu od šumskih pečuraka, uz pire od celera i pečeni krompir", "Pirinčane nudle sa piletinom, šargarepom i kikiriki sosom"],
    ["Ovsena kaša sa kakaom, malinom i grčkim jogurtom", "Kolač od višnje i ovsa sa vanila kremom", "Svinjski file sa sosom od suvih šljiva, uz pire od batata i kinou", "Tortilja sa ćuretinom, pečenom paprikom i jogurt dipom sa vlašcem"],
    ["Kajgana sa pečurkama, pilećom šunkom i hlebom od kiselog testa", "Posni kolač od maka i limuna sa kremom od indijskog oraha " + P, "Losos sa sosom od mirođije, uz pire od brokolija i pečeni krompir", "Pljeskavice od sočiva i povrća sa kinoom i dipom od pečene paprike"],
    ["Engleski mafin sa kajganom, pilećom šunkom i rukolom", "Ovsene kocke sa jabukom i kremom od urmi " + P, "Ćureći file sa sosom od pečene paprike, uz pire od karfiola i kus kus", "Činija sa svinjskim vratom, pečenim batatom, kupus salatom i jogurt dipom"],
    ["Tortilja sa musom od lososa, kuvanim jajetom i zelenom salatom", "Posni raw kolač sa kokosom i čokoladom " + P, "Tuna sa sosom od paradajza i maslina, uz pire od celera i integralni pirinač", "Heljdine nudle sa gamborima, povrćem i sosom od đumbira"],
    ["Fritata sa krompirom i paprikom, mus od sira i svinjska šunka", "Kolač od čokolade i banane sa vanila kremom", "Pileći file sa sosom od pečuraka i estragona, uz pire od šargarepe i heljdu", "Tortilja sa ćurećim ćuftama, salatom od kupusa i jogurt dipom"],
    ["Bejgl sa musom od jaja, pečenom paprikom i ćurećom šunkom", "Raw kolač sa malinom i bademom " + P, "Juneći but sa demiglas sosom, uz pire od brokolija i pečeni batat", "Svinjski file sa kinoom, pečenim povrćem i čimičuri salsom"],
]

B = '=B'  # (kao Balance): isto jelo kao Balance tog dana
# Posni meni
POSNO = [
    ["Ovsena kaša na bademovom mleku sa bananom, kikiriki puterom i biljnim proteinom", "Raw kolač sa višnjom i kakaom", "Oslić sa sosom od limuna i peršuna, uz pire od krompira i pečenu šargarepu", "Činija sa tunom, jasmin pirinčem, krastavcem i susam dresingom"],
    ["Burito sa musom od lososa, paprikom i avokadom", "Posni mafin od šargarepe i ovsa sa kremom od indijskog oraha", "Kuglice od sočiva u sosu od pečene paprike, uz pire od karfiola i bulgur", "Wok sa gamborima, brokolijem i pirinčanim nudlama"],
    ["Posne ovsene palačinke sa kremom od kikiriki putera i bananom", B, "Riblji paprikaš sa bukovačama i pireom od krompira", B],
    ["Otvoreni sendvič sa musom od tune, kremom od avokada i pečenim paradajzom", "Posni kolač od jabuke i cimeta sa kremom od urmi", "Orada sa salsom od paradajza i maslina, uz pire od celera i integralni pirinač", "Tortilja sa pečenim povrćem, humusom od pečene paprike i hrskavom leblebijom"],
    ["Bejgl sa posnim namazom od indijskog oraha, krastavcem i rukolom", B, "Brancin sa sosom od limuna i kapara, uz pire od krompira i boraniju", "Činija sa sočivom, bulgurom, pečenom bundevom i tahini dipom"],
    ["Posna ovsena pita sa tikvicama i šargarepom, uz mus od tune i zelenu salatu", B, "Losos sa sosom od pomorandže, uz pire od batata i basmati pirinač", "Heljdine nudle sa lignjama, kineskim kupusom i susamom"],
    ["Fritata od leblebijinog brašna sa krompirom i spanaćem, uz zelenu salatu", B, "Pastrmka sa sosom od pečuraka, uz pire od celera i kus kus", "Gambori sa limunom i belim lukom, kinoa sa povrćem i salsa od paradajza"],
    ["Posna kukuruzna pita sa spanaćem, uz mus od tune", B, "Brancin sa zelenim sosom, uz pire od krompira i pečenu šargarepu", "Tortilja sa falafelom, kupusom i tahini dipom"],
    ["Ovsena kaša na ovsenom mleku sa jabukom, cimetom, orasima i biljnim proteinom", "Posni ovseni kolač sa jabukom i kremom od indijskog oraha", "Ćufte od sočiva i povrća u sosu od paradajza, uz pire od krompira", "Oslić na marokanski način sa kus kusom, pečenom šargarepom i dipom od mente"],
    ["Posne ovsene palačinke sa kremom od lešnika i malinom", B, B, B],
    ["Burito sa musom od tune, kukuruzom i avokadom", B, "Orada u sosu od paradajza i bosiljka, uz pire od karfiola i orzo", "Pirinčane nudle sa lignjama, pečurkama i povrćem na kineski način"],
    ["Otvoreni sendvič sa kremom od avokada, pečenim pečurkama i posnim namazom od indijskog oraha", B, "Kari od leblebije i spanaća, uz pire od batata i integralni pirinač", "Gambori na mediteranski način sa kinoom, pečenim povrćem i salsom od paradajza"],
    ["Posni bejgl sa musom od tune, krastavcem i rukolom", B, "Pastrmka sa sosom od badema, uz pire od krompira i boraniju", "Tortilja sa hrskavim oslićem, krastavcem i tahini dipom"],
    ["Fritata od leblebijinog brašna sa krompirom i paprikom, uz zelenu salatu", B, "Skuša sa sosom od majkine dušice i limuna, uz pire od bundeve i bulgur", "Činija sa tunom, basmati pirinčem, brokolijem i dipom od senfa"],
    ["Ovsena kaša sa kakaom, malinom i biljnim proteinom", B, "Oslić sa sosom od kapara, uz pire od celera i pečeni krompir", "Pirinčane nudle sa gamborima, šargarepom i kikiriki sosom"],
    ["Burito sa pečenim povrćem, hrskavom leblebijom i kremom od avokada", "Posni kolač od višnje i ovsa sa kremom od kokosa", "Losos sa sosom od meda i senfa, uz pire od batata i kinou", "Činija sa puter pasuljem, heljdom, pečenom paprikom i pesto dipom"],
    ["Otvoreni sendvič sa musom od tune, kremom od avokada i rukolom", B, "Pastrmka sa sosom od mirođije, uz pire od brokolija i pečeni krompir", B],
    ["Posna ovsena pita sa brokolijem, uz mus od tune", B, "Losos sa sosom od pečene paprike, uz pire od karfiola i kus kus", "Činija sa falafelom, pečenim batatom, kupus salatom i tahini dipom"],
    ["Posne ovsene palačinke sa bananom i kremom od kikiriki putera", B, B, B],
    ["Fritata od leblebijinog brašna sa krompirom i paprikom, uz zelenu salatu", "Posni kolač od čokolade i banane sa kremom od kokosa", "Brancin u sosu od belog luka i peršuna, uz pire od šargarepe i heljdu", "Tortilja sa lignjama, salatom od kupusa i dipom od mente"],
    ["Bejgl sa kremom od avokada, pečenom paprikom i musom od lososa", B, "Gulaš od sočiva i povrća, uz pire od brokolija i pečeni batat", "Oslić sa kinoom, pečenim povrćem i čimičuri salsom"],
]

# Fish: doručak, ručak, večera (užina kao Balance, uz proteinski šejk)
FISH = [
    ["Otvoreni sendvič na hlebu od kiselog testa sa musom od jaja, musom od sira i krastavcem", "Losos sa sosom od sušenog paradajza, uz pire od karfiola i integralni pirinač", "Činija sa halumijem, pečenim batatom, crvenim kupusom i jogurt dipom"],
    ["Kajgana sa musom od lososa, pečenim paradajzom i integralnim hlepčićem", "Oslić sa velute sosom od mirođije, uz pire od pečene šargarepe i bulgur", "Tortilja sa pasuljem, pečenom paprikom i salsom od kukuruza"],
    ["Ovsena kaša sa borovnicama, bademom i grčkim jogurtom", "Orada sa sosom od maslina, uz pire od brokolija i kinou", "Ćufte od sočiva i povrća sa kus kusom, pečenom cveklom i dipom od mente"],
    ["Tortilja sa kajganom, musom od sira, salatom i začinjenim majonezom", "Brancin sa sosom od senfa, uz pire od bundeve i orzo sa spanaćem", "Leblebija na kineski način sa brokolijem, paprikom i jasmin pirinčem"],
    ["Bejgl sa salatom od jaja, rukolom i krastavcem", "Pastrmka sa zelenim sosom od začinskog bilja, uz pire od krompira i pečenu šargarepu", "Činija sa sočivom, bulgurom, pečenom bundevom, narom i tahini dipom"],
    ["Ovsena pita sa tikvicama i šargarepom, uz mus od lososa i zelenu salatu", "Tuna sa sosom od pečuraka, uz pire od batata i basmati pirinač", "Heljdine nudle sa edamameom, kineskim kupusom i susamom"],
    ["Fritata sa batatom i brokolijem, uz mus od sira i zelenu salatu", "Gambori u kremastom sosu od pečuraka sa pireom od krompira", "Pljeskavice od sočiva sa kinoom, pečenim povrćem i caciki dipom"],
    ["Kajgana sa vlašcem, pečenim paradajzom i musom od sira, uz integralni hlepčić", "Losos sa sosom od kapara, uz pire od krompira i pečenu šargarepu", "Tortilja sa halumijem, kukuruzom i salsom od paradajza"],
    ["Tramezzino sa musom od lososa, krastavcem i kuvanim jajetom", "Tuna u kremastom sosu od pečene paprike sa pireom od krompira", "Leblebija na marokanski način sa kus kusom, pečenom šargarepom i dipom od mente"],
    ["Kukuruzna pita sa prazilukom, mus od sira i kuvano jaje", "Orada sa sosom od limuna i đumbira, uz pire od celera i jasmin pirinač", "Činija sa pasuljem, bulgurom, pečenim povrćem i tahini dipom"],
    ["Ovsena kaša sa jabukom, cimetom i grčkim jogurtom", "Oslić u sosu od paradajza i bosiljka, uz pire od karfiola i orzo", "Pirinčane nudle sa edamameom, paprikom i susamom"],
    ["Fritata sa krompirom i tikvicama, mus od tune i zelena salata", "Brancin sa sosom od limuna i badema, uz pire od batata i integralni pirinač", "Halumi sa kinoom, pečenim povrćem i salsom od paradajza"],
    ["Bejgl sa salatom od jaja, krastavcem i rukolom", "Pastrmka sa sosom od mirođije, uz pire od krompira i boraniju", "Tortilja sa falafelom, krastavcem i caciki dipom"],
    ["Tortilja sa kajganom, musom od lososa i zelenom salatom", "Gambori u sosu od limuna, uz pire od bundeve i bulgur", "Činija sa pečenim karfiolom, leblebijom, basmati pirinčem i dipom od senfa"],
    ["Ovsena pita sa brokolijem, uz mus od tune i kuvano jaje", "Brancin sa sosom od limuna, uz pire od celera i pečeni krompir", "Pirinčane nudle sa hrskavom leblebijom, šargarepom i kikiriki sosom"],
    ["Ovsena kaša sa bananom, kakaom i grčkim jogurtom", "Losos sa sosom od meda i senfa, uz pire od batata i kinou", "Tortilja sa halumijem, pečenom paprikom i jogurt dipom sa vlašcem"],
    ["Kajgana sa musom od lososa, pečurkama i hlebom od kiselog testa", "Orada sa sosom od limuna i maslina, uz pire od brokolija i pečeni krompir", "Falafel sa kinoom, pečenim povrćem i dipom od pečene paprike"],
    ["Engleski mafin sa kajganom, musom od sira i rukolom", "Tuna sa sosom od pečene paprike, uz pire od karfiola i kus kus", "Činija sa pasuljem, pečenim batatom, kupus salatom i jogurt dipom"],
    ["Tortilja sa kajganom, musom od sira i zelenom salatom", "Pastrmka sa sosom od kapara, uz pire od celera i integralni pirinač", "Heljdine nudle sa edamameom, povrćem i sosom od đumbira"],
    ["Fritata sa krompirom i paprikom, mus od lososa i zelena salata", "Oslić sa sosom od pečuraka i estragona, uz pire od šargarepe i heljdu", "Tortilja sa falafelom, salatom od kupusa i jogurt dipom"],
    ["Bejgl sa musom od jaja, pečenom paprikom i musom od sira", "Gambori u sosu od belog luka, uz pire od brokolija i pečeni batat", "Halumi sa kinoom, pečenim povrćem i čimičuri salsom"],
]

# Vegetarijanski i vegan: doručak vegetarijanski, doručak vegan, ručak, večera[, večera vegan]
VEG = [
    ["Otvoreni sendvič na hlebu od kiselog testa sa musom od jaja, musom od sira i krastavcem", "Ovsena kaša na bademovom mleku sa bananom, kikiriki puterom i biljnim proteinom", "Kuglice od leblebije u sosu od sušenog paradajza, uz pire od karfiola i integralni pirinač", "Činija sa pečenim tofuom, batatom, crvenim kupusom i tahini dipom"],
    ["Kajgana sa musom od sira, pečenim paradajzom i integralnim hlepčićem", "Posna proja sa tofu kajganom, pečenom paprikom i avokadom", "Sejtan sa sosom od zelenog bibera, uz pire od pečene šargarepe i bulgur", "Tortilja sa pasuljem, pečenom paprikom i salsom od kukuruza"],
    ["Ovsena kaša sa borovnicama, bademom i grčkim jogurtom", "Posne ovsene palačinke sa kremom od kikiriki putera i bananom", "Pečeni tofu sa sosom od limuna i kapara, uz pire od brokolija i kinou", "Falafel sa kus kusom, pečenom cveklom i tahini dipom"],
    ["Tortilja sa kajganom, musom od sira, salatom i začinjenim majonezom", "Otvoreni sendvič sa tofu kajganom, kremom od avokada i pečenim paradajzom", "Sojini medaljoni sa sosom od senfa, uz pire od bundeve i orzo sa spanaćem", "Leblebija na kineski način sa brokolijem, paprikom i jasmin pirinčem"],
    ["Bejgl sa salatom od jaja, rukolom i krastavcem", "Bejgl sa posnim namazom od indijskog oraha, krastavcem i rukolom", "Kuglice od pasulja sa zelenim sosom od začinskog bilja, uz pire od krompira i pečenu šargarepu", "Halumi sa bulgurom, pečenom bundevom, narom i jogurt dipom od mente", "Činija sa sočivom, bulgurom, pečenom bundevom i tahini dipom"],
    ["Ovsena pita sa tikvicama i šargarepom, mus od sira i kuvano jaje", "Posna ovsena pita sa tikvicama i šargarepom, uz hrskavu leblebiju i zelenu salatu", "Sejtan sa sosom od šumskih pečuraka, uz pire od batata i basmati pirinač", "Heljdine nudle sa tofuom, kineskim kupusom i susamom"],
    ["Fritata sa batatom i brokolijem, uz mus od sira i zelenu salatu", "Fritata od leblebijinog brašna sa krompirom i spanaćem, uz zelenu salatu", "Stroganov od pečuraka i sojinih ljuspica sa pireom od krompira", "Pljeskavice od sočiva sa kinoom, pečenim povrćem i dipom od krastavca"],
    ["Kajgana sa musom od sira, spanaćem i hlebom od kiselog testa", "Posna kukuruzna pita sa spanaćem, uz tofu kajganu", "Sejtan sa tamnim sosom od povrća, uz pire od krompira i pečenu šargarepu", "Tortilja sa sojinim ljuspicama na meksički način, kukuruzom i salsom od paradajza"],
    ["Tramezzino sa salatom od jaja, krastavcem i musom od sira", "Ovsena kaša na ovsenom mleku sa jabukom, cimetom, orasima i biljnim proteinom", "Paprikaš od sočiva i bukovača sa pireom od krompira", "Leblebija na marokanski način sa kus kusom, pečenom šargarepom i dipom od mente"],
    ["Kukuruzna pita sa prazilukom, mus od sira i kuvano jaje", "Posne ovsene palačinke sa kremom od lešnika i malinom", "Tofu sa sosom od pomorandže, uz pire od celera i jasmin pirinač", "Činija sa pasuljem, bulgurom, pečenim povrćem i tahini dipom"],
    ["Ovsena kaša sa bananom, kikiriki puterom i grčkim jogurtom", "Burito sa tofu kajganom, kukuruzom i avokadom", "Kuglice od leblebije u sosu od paradajza i bosiljka, uz pire od karfiola i orzo", "Sejtan na kineski način sa pirinčanim nudlama, paprikom i susamom"],
    ["Fritata sa krompirom i tikvicama, mus od sira i zelena salata", "Otvoreni sendvič sa kremom od avokada, pečenim pečurkama i posnim namazom od indijskog oraha", "Ćufte od zelenog sočiva sa sosom od limuna, uz pire od batata i integralni pirinač", "Tofu sa kinoom, pečenim povrćem i salsom od paradajza"],
    ["Bejgl sa salatom od jaja, krastavcem i rukolom", "Posni bejgl sa namazom od indijskog oraha, krastavcem i rukolom", "Gulaš od sojinih ljuspica i povrća sa pireom od krompira", "Tortilja sa falafelom, krastavcem i tahini dipom"],
    ["Tortilja sa salatom od jaja, musom od sira i zelenom salatom", "Fritata od leblebijinog brašna sa krompirom i paprikom, uz zelenu salatu", "Sejtan sa sosom od majkine dušice i limuna, uz pire od bundeve i bulgur", "Činija sa tofuom, basmati pirinčem, brokolijem i dipom od senfa"],
    ["Ovsena pita sa brokolijem, mus od sira i kuvano jaje", "Ovsena kaša sa kakaom, malinom i biljnim proteinom", "Sejtan u sosu od šumskih pečuraka, uz pire od celera i pečeni krompir", "Pirinčane nudle sa tofuom, šargarepom i kikiriki sosom"],
    ["Ovsena kaša sa kakaom, malinom i grčkim jogurtom", "Bejgl sa tofu kajganom, paprikom i avokadom", "Kari od leblebije i spanaća, uz pire od batata i kinou", "Tortilja sa pasuljem, pečenom paprikom i dipom od vlašca"],
    ["Kajgana sa pečurkama, musom od sira i hlebom od kiselog testa", "Otvoreni sendvič sa kremom od avokada, pečenim paradajzom i posnim namazom od indijskog oraha", "Tofu sa sosom od mirođije, uz pire od brokolija i pečeni krompir", "Pljeskavice od sočiva i povrća sa kinoom i dipom od pečene paprike"],
    ["Engleski mafin sa kajganom, sirom i rukolom", "Posna ovsena pita sa brokolijem i pečurkama, uz biljni jogurt i semenke", "Sejtan sa sosom od pečene paprike, uz pire od karfiola i kus kus", "Činija sa falafelom, pečenim batatom, kupus salatom i tahini dipom"],
    ["Tortilja sa salatom od jaja, musom od sira i zelenom salatom", "Posne ovsene palačinke sa bananom i kremom od kikiriki putera", "Ćufte od sojinih ljuspica u sosu od paradajza, uz pire od celera i integralni pirinač", "Heljdine nudle sa povrćem, hrskavom leblebijom i sosom od đumbira"],
    ["Fritata sa krompirom i paprikom, mus od sira i zelena salata", "Fritata od leblebijinog brašna sa krompirom i paprikom, uz zelenu salatu", "Kuglice od pasulja sa sosom od pečuraka, uz pire od šargarepe i heljdu", "Tortilja sa sejtanom, salatom od kupusa i dipom od mente"],
    ["Bejgl sa musom od jaja, pečenom paprikom i rukolom", "Bejgl sa kremom od avokada, pečenom paprikom i namazom od indijskog oraha", "Gulaš od sočiva i povrća, uz pire od brokolija i pečeni batat", "Tofu sa kinoom, pečenim povrćem i čimičuri salsom"],
]

MENUS = ['Balance', 'Fish', 'Vegetarijanski', 'Vegan', 'Posno']


def dish(name, posno=False):
    if name.endswith(' ' + P):
        name, posno = name[:-len(P) - 1], True
    # "Posni/Posna/Posne ..." u nazivu je posno jelo (kao na sajtu do sada)
    return {'jelo': name, 'posno': posno or name.lower().startswith('posn')}


def main():
    assert all(len(x) == 21 for x in (BALANCE, POSNO, FISH, VEG))
    start = datetime.date(2026, 11, 30)
    dates = [(start + datetime.timedelta(days=i)).isoformat() for i in range(21)]
    bal = [[dish(n) for n in day] for day in BALANCE]
    pos = []
    for i, day in enumerate(POSNO):
        # sve u posnom meniju je posno
        pos.append([dict(bal[i][k], posno=True) if n == B else dish(n, True) for k, n in enumerate(day)])
    fish =[[dish(d), bal[i][1], dish(r), dish(v)] for i, (d, r, v) in enumerate(FISH)]
    veg, vegan = [], []
    for i, row in enumerate(VEG):
        dv, dvg, r, v = row[:4]
        vv = row[4] if len(row) > 4 else v
        veg.append([dish(dv), bal[i][1], dish(r), dish(v)])
        vegan.append([dish(dvg), pos[i][1], dish(r), dish(vv)])
    out = {
        'period': '2026-11-30/2026-12-20',
        'izvor': 'Nutribox_jelovnik_30.11-20.12.2026.pdf (Vuksan Vasić, 27.11.2026); bez kcal i makroa po jelu',
        'datumi': dates,
        'meniji': MENUS,
        'obroci': ['Doručak', 'Užina', 'Ručak', 'Večera'],
        'sejk_uz_uzinu': ['Fish', 'Vegetarijanski', 'Vegan'],
        'm': {'Balance': bal, 'Fish': fish, 'Vegetarijanski': veg, 'Vegan': vegan, 'Posno': pos},
    }
    p = repo / 'jelovnik' / 'jelovnik-2026-11-30.json'
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    names = sorted({d['jelo'] for m in out['m'].values() for day in m for d in day})
    print('ok', p.relative_to(repo), len(names), 'unique dishes')


if __name__ == '__main__':
    main()
