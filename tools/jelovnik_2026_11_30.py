"""Nutribox menu 30.11. to 20.12.2026, transcribed from Vuksan's PDFs. Writes jelovnik/jelovnik-2026-11-30.json.

    python3 tools/jelovnik_2026_11_30.py

Sources (klijenti/nutribox/izvori/, Vuksan Vasić, sent 03.12.2026):
- Nutribox_jelovnik_30.11-20.12.2026_2.pdf: second version. Balance breakfast, lunch and dinner
  are new (14-day protein rotation); snacks, Posno, Fish, Vegetarijanski and Vegan are unchanged.
  Adds "Alternativna jela (izbor B)": instead of the main breakfast, lunch or dinner the customer
  can pick the alternative. Snacks have no alternative.
- Nutribox_osnovno_i_alternativa_30.11-20.12.2026_3.pdf: the same main dishes and alternatives,
  one table per menu and week (used for the transcription; both PDFs agree).
The first version (Nutribox_jelovnik_30.11-20.12.2026.pdf, 27.11.2026) is in git history.

The PDFs have dish names only (no kcal or macros). Rules from the PDF applied here:
- Fish and Vegetarijanski get the Balance snack (uz proteinski šejk).
- Vegan gets the Posno snack (Balance snack when it is posno, otherwise Posno's own).
- Vegetarijanski and Vegan share lunch and dinner and their alternatives; breakfast differs;
  dinner on 4.12. differs (the alternative is shared).
- Posno lunch and dinner are written out in full: the "(kao Balance)" notes in the PDF refer to
  the first Balance version. B in the Posno snack column means the Balance snack of that day.
- "(posno)" on a Balance snack marks it as posno.
"""
import datetime
import json
from pathlib import Path

repo = Path(__file__).resolve().parent.parent
P = '(posno)'
B = '=B'  # užina kao Balance tog dana

# Balance: doručak, užina, ručak, večera; užina sa (posno) je posna
BALANCE = [
    # 1. nedelja
    ["Kukuruzna pita sa musom od jaja i salatom", "Chia puding sa kokosom i kakaom", "Svinjski gulaš", "Piletina na mediteranskom kus kusu sa čimičurijem"],
    ["Wrap sa musom od jaja i salatom", "Ovsena kaša sa kikiriki puterom i kokosom", "Juneće ćufte na pireu od tikvice i praziluka sa heljdom", "Lak kare na basmati pirinču sa povrćem u soja sosu"],
    ["Ovsena kaša sa jabukom, cimetom i orasima, uz grčki jogurt", "Raw kocka od šargarepe sa kremom od indijskog oraha " + P, "Losos sa sosom od limuna, uz pire od brokolija i pirinač sa povrćem", "Juneća pljeskavica sa pečenim krompirom, šopskom salatom i ajvarom"],
    ["Tortilja sa kajganom, musom od sira, salatom i začinjenim majonezom", "Kolač od jabuke i cimeta sa vanila kremom", "Pileći file sa sosom od senfa, uz pire od krompira i pečenu šargarepu", "Krmenadla na kineski način sa povrćem i pirinčem"],
    ["Bejgl sa musom od lososa, kuvanim jajetom i rukolom", "Posni čokoladni mafin sa kremom od kikiriki putera " + P, "Brancin sa sosom od belog luka i peršuna, uz pire od krompira i blitvu", "Ćuretina sa pirinčem, grilovanim povrćem i jogurt dipom"],
    ["Ovsena pita sa tikvicama i šargarepom, mus od sira i svinjska šunka", "Raw brownie sa orasima i kremom od maline " + P, "Juneći gulaš sa pireom od krompira", "Tortilja sa piletinom, pečenom paprikom, salatom i ajvarom"],
    ["Fritata sa batatom i brokolijem, uz ćureću šunku i zelenu salatu", "Posni mafin od banane i ovsa sa kakao kremom " + P, "Krmenadla sa sosom od pečuraka, uz pire od celera i pirinač", "Ćuretina sa limunom i origanom, pečeni krompir i caciki"],
    # 2. nedelja
    ["Kajgana sa musom od sira, spanaćem i hlebom od kiselog testa", "Raw kocka od kakaa i lešnika " + P, "Juneći ramstek sa sosom od zelenog bibera, uz pire od krompira", "Losos sa pirinčem, grilovanim povrćem i tartar sosom"],
    ["Tramezzino sa salatom od jaja, krastavcem i svinjskom šunkom", "Ovseni kolač sa jabukom i kremom od vanile", "Ćureći paprikaš sa pireom od krompira", "Tortilja sa svinjskim vratom, salatom od kupusa i jogurt dipom"],
    ["Kukuruzna pita sa prazilukom, mus od lososa i kuvano jaje", "Posni chia puding sa kakaom i višnjom " + P, "Tuna stejk sa sosom od limuna, uz pire od karfiola i pirinač sa povrćem", "Integralne špagete bolonjeze"],
    ["Engleski mafin sa kajganom, ćurećom šunkom i rukolom", "Banana bread sa kremom od lešnika i kakaa " + P, "Krmenadla sa demiglas sosom, uz pire od krompira i boraniju", "Piletina sa mediteranskim kus kusom, grilovanim povrćem i caciki"],
    ["Ovsena kaša sa bananom, kikiriki puterom i grčkim jogurtom", "Posni brownie od urmi sa kremom od kokosa " + P, "Orada sa sosom od belog vina, uz pire od brokolija i integralni pirinač", "Činija sa ćuretinom, pečenim krompirom, zelenom salatom i jogurt dipom"],
    ["Bejgl sa salatom od jaja, ćurećom šunkom i krastavcem", "Posni mafin od kakaa i višnje sa kremom od kokosa " + P, "Juneći gulaš sa pireom od krompira i celera", "Tortilja sa pilećim girosom, krastavcem i caciki dipom"],
    ["Tortilja sa salatom od jaja, pilećom šunkom i zelenom salatom", "Kolač od bundeve i cimeta sa kremom od urmi " + P, "Svinjski vrat sa demiglas sosom, uz pire od celera i pirinač", "Ćuretina sa pečenim krompirom, brokolijem i dipom od senfa"],
    # 3. nedelja
    ["Ovsena pita sa brokolijem, mus od sira i ćureća šunka", "Raw čizkejk od indijskog oraha sa borovnicama " + P, "Juneći ramstek sa demiglas sosom, uz pire od celera i pečeni krompir", "Tuna stejk sa pirinčem, grilovanim povrćem i dipom od limuna"],
    ["Ovsena kaša sa kakaom, malinom i grčkim jogurtom", "Kolač od višnje i ovsa sa vanila kremom", "Ćureći file sa sosom od pečene paprike, uz pire od krompira", "Tortilja sa svinjskim vratom, paradajzom, salatom i ajvarom"],
    ["Otvoreni sendvič sa paštetom od tune, rukolom i kuvanim jajetom", "Posni kolač od maka i limuna sa kremom od indijskog oraha " + P, "Losos sa sosom od mirođije, uz pire od brokolija i pečeni krompir", "Juneće ćufte sa pirinčem, grilovanim povrćem i jogurt dipom"],
    ["Engleski mafin sa kajganom, pilećom šunkom i rukolom", "Ovsene kocke sa jabukom i kremom od urmi " + P, "Pileći file u kremastom sosu od pečuraka, uz pire od krompira", "Činija sa krmenadlom, pirinčem, kupus salatom i jogurt dipom"],
    ["Ovsena kaša sa kruškom, orasima i grčkim jogurtom", "Posni raw kolač sa kokosom i čokoladom " + P, "Brancin sa sosom od belog luka i peršuna, uz pire od celera i integralni pirinač", "Ćuretina sa pečenim krompirom, zelenom salatom i caciki dipom"],
    ["Fritata sa krompirom i paprikom, mus od sira i svinjska šunka", "Kolač od čokolade i banane sa vanila kremom", "Juneći gulaš sa pireom od krompira", "Tortilja sa piletinom, zelenom salatom i caciki dipom"],
    ["Bejgl sa musom od jaja, pečenom paprikom i ćurećom šunkom", "Raw kolač sa malinom i bademom " + P, "Krmenadla sa demiglas sosom, uz pire od brokolija i pečeni krompir", "Ćuretina sa pirinčem, grilovanim povrćem i čimičuri salsom"],
]

# Balance alternative (izbor B): doručak, ručak, večera; užina nema alternativu
BALANCE_ALT = [
    # 1. nedelja
    ["Integralni sendvič sa ćurećom šunkom, sirom i paradajzom", "Juneća pljeskavica sa pečenim krompirom i kupus salatom", "Tuna sa pirinčem i grilovanim povrćem"],
    ["Proja sa sirom i jogurtom", "Pileći file u sosu od paradajza sa pireom od krompira", "Ćureći file sa pečenim krompirom i salatom"],
    ["Kajgana sa sirom i paradajzom, uz integralni hleb", "Pileći file sa kus kusom i grilovanim povrćem", "Svinjski vrat u lepinji sa salatom i ajvarom"],
    ["Sendvič od integralnog hleba sa pilećom šunkom, sirom i povrćem", "Juneće ćufte sa pečenim krompirom i salatom", "Tuna sa pirinčem i salatom"],
    ["Integralni hleb sa namazom od tune, paradajzom i krastavcem", "Oslić sa blitvom i krompirom", "Pileći file sa kus kusom i salatom"],
    ["Kuvana jaja sa sirom, paradajzom i integralnim hlebom", "Svinjski gulaš sa pirinčem", "Losos sa pirinčem i grilovanim povrćem"],
    ["Omlet sa sirom i svinjskom šunkom, uz salatu i integralni hleb", "Juneće ćufte sa pirinčem i grilovanim povrćem", "Pileći file sa kus kusom i caciki"],
    # 2. nedelja
    ["Sendvič od integralnog hleba sa ćurećom šunkom, sirom i povrćem", "Pileći file sa grilovanim povrćem i pečenim krompirom", "Svinjski vrat sa kus kusom i salatom"],
    ["Proja sa sirom i jogurtom", "Juneće ćufte sa pirinčem i salatom", "Tuna sa pirinčem i kupus salatom"],
    ["Integralni hleb sa namazom od tune, paradajzom i krastavcem", "Pileći file sa pečenim krompirom i salatom", "Svinjski vrat u lepinji sa salatom"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Juneće ćufte sa pirinčem i boranijom", "Losos sa pirinčem i caciki"],
    ["Kajgana sa sirom i paradajzom, uz integralni hleb", "Losos sa kus kusom i grilovanim povrćem", "Tortilja sa svinjskim vratom i salatom"],
    ["Omlet sa sirom i paprikom, uz integralni hleb", "Svinjski gulaš sa pirinčem", "Tuna sa pirinčem i salatom"],
    ["Integralni hleb sa mladim sirom, paradajzom i jogurtom", "Juneće ćufte sa pirinčem i boranijom", "Losos sa kus kusom i brokolijem"],
    # 3. nedelja
    ["Omlet sa brokolijem i svinjskom šunkom, uz integralni hleb", "Pileći file sa grilovanim povrćem i pečenim krompirom", "Svinjski vrat sa kus kusom i salatom"],
    ["Kajgana sa sirom i paradajzom, uz integralni hleb", "Losos sa pirinčem i salatom", "Juneća pljeskavica sa pirinčem, salatom i ajvarom"],
    ["Proja sa sirom i jogurtom", "Pileći file sa kus kusom i grilovanim povrćem", "Svinjski vrat u lepinji sa salatom i jogurt dipom"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Juneće ćufte sa pečenim krompirom i salatom", "Tuna sa pirinčem i kupus salatom"],
    ["Omlet sa sirom i paprikom, uz integralni hleb", "Oslić sa pirinčem i blitvom", "Svinjski vrat sa kus kusom i caciki"],
    ["Sendvič od integralnog hleba sa ćurećom šunkom i povrćem", "Svinjski gulaš sa pirinčem", "Losos sa pirinčem i salatom"],
    ["Integralni hleb sa mladim sirom, svinjskom šunkom i povrćem", "Juneće ćufte sa kus kusom i brokolijem", "Tuna sa pirinčem i salatom"],
]

# Posni meni: doručak, užina, ručak, večera. B = užina kao Balance tog dana
POSNO = [
    # 1. nedelja
    ["Ovsena kaša na bademovom mleku sa bananom, kikiriki puterom i biljnim proteinom", "Raw kolač sa višnjom i kakaom", "Oslić sa sosom od limuna i peršuna, uz pire od krompira i pečenu šargarepu", "Činija sa tunom, jasmin pirinčem, krastavcem i susam dresingom"],
    ["Burito sa musom od lososa, paprikom i avokadom", "Posni mafin od šargarepe i ovsa sa kremom od indijskog oraha", "Kuglice od sočiva u sosu od pečene paprike, uz pire od karfiola i bulgur", "Wok sa gamborima, brokolijem i pirinčanim nudlama"],
    ["Posne ovsene palačinke sa kremom od kikiriki putera i bananom", B, "Riblji paprikaš sa bukovačama i pireom od krompira", "Falafel sa kus kusom, pečenom cveklom i tahini dipom"],
    ["Otvoreni sendvič sa musom od tune, kremom od avokada i pečenim paradajzom", "Posni kolač od jabuke i cimeta sa kremom od urmi", "Orada sa salsom od paradajza i maslina, uz pire od celera i integralni pirinač", "Tortilja sa pečenim povrćem, humusom od pečene paprike i hrskavom leblebijom"],
    ["Bejgl sa posnim namazom od indijskog oraha, krastavcem i rukolom", B, "Brancin sa sosom od limuna i kapara, uz pire od krompira i boraniju", "Činija sa sočivom, bulgurom, pečenom bundevom i tahini dipom"],
    ["Posna ovsena pita sa tikvicama i šargarepom, uz mus od tune i zelenu salatu", B, "Losos sa sosom od pomorandže, uz pire od batata i basmati pirinač", "Heljdine nudle sa lignjama, kineskim kupusom i susamom"],
    ["Fritata od leblebijinog brašna sa krompirom i spanaćem, uz zelenu salatu", B, "Pastrmka sa sosom od pečuraka, uz pire od celera i kus kus", "Gambori sa limunom i belim lukom, kinoa sa povrćem i salsa od paradajza"],
    # 2. nedelja
    ["Posna kukuruzna pita sa spanaćem, uz mus od tune", B, "Brancin sa zelenim sosom, uz pire od krompira i pečenu šargarepu", "Tortilja sa falafelom, kupusom i tahini dipom"],
    ["Ovsena kaša na ovsenom mleku sa jabukom, cimetom, orasima i biljnim proteinom", "Posni ovseni kolač sa jabukom i kremom od indijskog oraha", "Ćufte od sočiva i povrća u sosu od paradajza, uz pire od krompira", "Oslić na marokanski način sa kus kusom, pečenom šargarepom i dipom od mente"],
    ["Posne ovsene palačinke sa kremom od lešnika i malinom", B, "Losos sa sosom od pomorandže, uz pire od celera i jasmin pirinač", "Činija sa hrskavom leblebijom, bulgurom, pečenim povrćem i tahini dipom"],
    ["Burito sa musom od tune, kukuruzom i avokadom", B, "Orada u sosu od paradajza i bosiljka, uz pire od karfiola i orzo", "Pirinčane nudle sa lignjama, pečurkama i povrćem na kineski način"],
    ["Otvoreni sendvič sa kremom od avokada, pečenim pečurkama i posnim namazom od indijskog oraha", B, "Kari od leblebije i spanaća, uz pire od batata i integralni pirinač", "Gambori na mediteranski način sa kinoom, pečenim povrćem i salsom od paradajza"],
    ["Posni bejgl sa musom od tune, krastavcem i rukolom", B, "Pastrmka sa sosom od badema, uz pire od krompira i boraniju", "Tortilja sa hrskavim oslićem, krastavcem i tahini dipom"],
    ["Fritata od leblebijinog brašna sa krompirom i paprikom, uz zelenu salatu", B, "Skuša sa sosom od majkine dušice i limuna, uz pire od bundeve i bulgur", "Činija sa tunom, basmati pirinčem, brokolijem i dipom od senfa"],
    # 3. nedelja
    ["Ovsena kaša sa kakaom, malinom i biljnim proteinom", B, "Oslić sa sosom od kapara, uz pire od celera i pečeni krompir", "Pirinčane nudle sa gamborima, šargarepom i kikiriki sosom"],
    ["Burito sa pečenim povrćem, hrskavom leblebijom i kremom od avokada", "Posni kolač od višnje i ovsa sa kremom od kokosa", "Losos sa sosom od meda i senfa, uz pire od batata i kinou", "Činija sa puter pasuljem, heljdom, pečenom paprikom i pesto dipom"],
    ["Otvoreni sendvič sa musom od tune, kremom od avokada i rukolom", B, "Pastrmka sa sosom od mirođije, uz pire od brokolija i pečeni krompir", "Pljeskavice od sočiva i povrća sa kinoom i dipom od pečene paprike"],
    ["Posna ovsena pita sa brokolijem, uz mus od tune", B, "Losos sa sosom od pečene paprike, uz pire od karfiola i kus kus", "Činija sa falafelom, pečenim batatom, kupus salatom i tahini dipom"],
    ["Posne ovsene palačinke sa bananom i kremom od kikiriki putera", B, "Tuna sa sosom od paradajza i maslina, uz pire od celera i integralni pirinač", "Heljdine nudle sa gamborima, povrćem i sosom od đumbira"],
    ["Fritata od leblebijinog brašna sa krompirom i paprikom, uz zelenu salatu", "Posni kolač od čokolade i banane sa kremom od kokosa", "Brancin u sosu od belog luka i peršuna, uz pire od šargarepe i heljdu", "Tortilja sa lignjama, salatom od kupusa i dipom od mente"],
    ["Bejgl sa kremom od avokada, pečenom paprikom i musom od lososa", B, "Gulaš od sočiva i povrća, uz pire od brokolija i pečeni batat", "Oslić sa kinoom, pečenim povrćem i čimičuri salsom"],
]

# Posni meni alternative: doručak, ručak, večera
POSNO_ALT = [
    # 1. nedelja
    ["Integralni hleb sa namazom od tune, paradajzom i krastavcem", "Brancin sa blitvom i krompirom", "Salata od leblebije sa pirinčem, krastavcem i paradajzom"],
    ["Integralni hleb sa sardinom, paradajzom i crnim lukom", "Losos sa pečenim krompirom i salatom", "Lignje sa pirinčem i povrćem"],
    ["Posna proja sa namazom od tune i ajvarom", "Paprikaš od sočiva sa pirinčem", "Oslić u lepinji sa salatom i ajvarom"],
    ["Integralni hleb sa sardinom i povrćem", "Pastrmka sa krompirom i blitvom", "Tuna sa pečenim krompirom i salatom"],
    ["Integralni hleb sa ajvarom, pečenom paprikom i namazom od tune", "Oslić sa blitvom i krompirom", "Gambori sa pirinčem i povrćem"],
    ["Integralni hleb sa sardinom, paradajzom i lukom", "Tuna sa pečenim krompirom i salatom", "Leblebija sa kus kusom i salatom"],
    ["Posna proja sa namazom od tune i ajvarom", "Oslić sa pečenim krompirom i salatom", "Sočivo sa pirinčem i salatom"],
    # 2. nedelja
    ["Integralni hleb sa sardinom, paradajzom i lukom", "Oslić sa blitvom i krompirom", "Tuna sa pirinčem i salatom"],
    ["Integralni hleb sa namazom od tune i povrćem", "Losos sa pirinčem i salatom", "Gambori sa pirinčem i blitvom"],
    ["Posna proja sa ajvarom i sardinom", "Tuna sa pečenim krompirom i salatom", "Pasulj sa pečenim krompirom i salatom"],
    ["Integralni hleb sa sardinom i povrćem", "Brancin sa krompirom i blitvom", "Sočivo sa pirinčem i salatom"],
    ["Posna proja sa namazom od tune i ajvarom", "Losos sa spanaćem i pirinčem", "Tuna sa kus kusom i salatom"],
    ["Integralni hleb sa sardinom, paradajzom i lukom", "Losos sa blitvom i krompirom", "Leblebija sa pirinčem i salatom"],
    ["Integralni hleb sa namazom od tune i povrćem", "Oslić sa pečenim krompirom i salatom", "Salata od pasulja sa pirinčem, paradajzom i krastavcem"],
    # 3. nedelja
    ["Integralni hleb sa namazom od tune, paradajzom i krastavcem", "Pastrmka sa blitvom i krompirom", "Lignje sa pirinčem i povrćem"],
    ["Posna proja sa sardinom i ajvarom", "Brancin sa pečenim krompirom i salatom", "Tuna sa pirinčem i salatom"],
    ["Integralni hleb sa sardinom i povrćem", "Orada sa pirinčem i salatom", "Oslić u lepinji sa salatom"],
    ["Posna proja sa sardinom i ajvarom", "Tuna sa pirinčem i salatom", "Pljeskavica od sočiva u lepinji sa salatom i ajvarom"],
    ["Integralni hleb sa namazom od tune i povrćem", "Oslić sa pečenim krompirom i salatom", "Leblebija sa pečenim krompirom i salatom"],
    ["Posna proja sa namazom od tune i ajvarom", "Losos sa blitvom i krompirom", "Pasulj sa pirinčem i salatom"],
    ["Integralni hleb sa sardinom, paradajzom i lukom", "Tuna sa pirinčem i povrćem", "Gambori sa pirinčem i blitvom"],
]

# Fish: doručak, ručak, večera (užina kao Balance, uz proteinski šejk)
FISH = [
    # 1. nedelja
    ["Otvoreni sendvič na hlebu od kiselog testa sa musom od jaja, musom od sira i krastavcem", "Losos sa sosom od sušenog paradajza, uz pire od karfiola i integralni pirinač", "Činija sa halumijem, pečenim batatom, crvenim kupusom i jogurt dipom"],
    ["Kajgana sa musom od lososa, pečenim paradajzom i integralnim hlepčićem", "Oslić sa velute sosom od mirođije, uz pire od pečene šargarepe i bulgur", "Tortilja sa pasuljem, pečenom paprikom i salsom od kukuruza"],
    ["Ovsena kaša sa borovnicama, bademom i grčkim jogurtom", "Orada sa sosom od maslina, uz pire od brokolija i kinou", "Ćufte od sočiva i povrća sa kus kusom, pečenom cveklom i dipom od mente"],
    ["Tortilja sa kajganom, musom od sira, salatom i začinjenim majonezom", "Brancin sa sosom od senfa, uz pire od bundeve i orzo sa spanaćem", "Leblebija na kineski način sa brokolijem, paprikom i jasmin pirinčem"],
    ["Bejgl sa salatom od jaja, rukolom i krastavcem", "Pastrmka sa zelenim sosom od začinskog bilja, uz pire od krompira i pečenu šargarepu", "Činija sa sočivom, bulgurom, pečenom bundevom, narom i tahini dipom"],
    ["Ovsena pita sa tikvicama i šargarepom, uz mus od lososa i zelenu salatu", "Tuna sa sosom od pečuraka, uz pire od batata i basmati pirinač", "Heljdine nudle sa edamameom, kineskim kupusom i susamom"],
    ["Fritata sa batatom i brokolijem, uz mus od sira i zelenu salatu", "Gambori u kremastom sosu od pečuraka sa pireom od krompira", "Pljeskavice od sočiva sa kinoom, pečenim povrćem i caciki dipom"],
    # 2. nedelja
    ["Kajgana sa vlašcem, pečenim paradajzom i musom od sira, uz integralni hlepčić", "Losos sa sosom od kapara, uz pire od krompira i pečenu šargarepu", "Tortilja sa halumijem, kukuruzom i salsom od paradajza"],
    ["Tramezzino sa musom od lososa, krastavcem i kuvanim jajetom", "Tuna u kremastom sosu od pečene paprike sa pireom od krompira", "Leblebija na marokanski način sa kus kusom, pečenom šargarepom i dipom od mente"],
    ["Kukuruzna pita sa prazilukom, mus od sira i kuvano jaje", "Orada sa sosom od limuna i đumbira, uz pire od celera i jasmin pirinač", "Činija sa pasuljem, bulgurom, pečenim povrćem i tahini dipom"],
    ["Ovsena kaša sa jabukom, cimetom i grčkim jogurtom", "Oslić u sosu od paradajza i bosiljka, uz pire od karfiola i orzo", "Pirinčane nudle sa edamameom, paprikom i susamom"],
    ["Fritata sa krompirom i tikvicama, mus od tune i zelena salata", "Brancin sa sosom od limuna i badema, uz pire od batata i integralni pirinač", "Halumi sa kinoom, pečenim povrćem i salsom od paradajza"],
    ["Bejgl sa salatom od jaja, krastavcem i rukolom", "Pastrmka sa sosom od mirođije, uz pire od krompira i boraniju", "Tortilja sa falafelom, krastavcem i caciki dipom"],
    ["Tortilja sa kajganom, musom od lososa i zelenom salatom", "Gambori u sosu od limuna, uz pire od bundeve i bulgur", "Činija sa pečenim karfiolom, leblebijom, basmati pirinčem i dipom od senfa"],
    # 3. nedelja
    ["Ovsena pita sa brokolijem, uz mus od tune i kuvano jaje", "Brancin sa sosom od limuna, uz pire od celera i pečeni krompir", "Pirinčane nudle sa hrskavom leblebijom, šargarepom i kikiriki sosom"],
    ["Ovsena kaša sa bananom, kakaom i grčkim jogurtom", "Losos sa sosom od meda i senfa, uz pire od batata i kinou", "Tortilja sa halumijem, pečenom paprikom i jogurt dipom sa vlašcem"],
    ["Kajgana sa musom od lososa, pečurkama i hlebom od kiselog testa", "Orada sa sosom od limuna i maslina, uz pire od brokolija i pečeni krompir", "Falafel sa kinoom, pečenim povrćem i dipom od pečene paprike"],
    ["Engleski mafin sa kajganom, musom od sira i rukolom", "Tuna sa sosom od pečene paprike, uz pire od karfiola i kus kus", "Činija sa pasuljem, pečenim batatom, kupus salatom i jogurt dipom"],
    ["Tortilja sa kajganom, musom od sira i zelenom salatom", "Pastrmka sa sosom od kapara, uz pire od celera i integralni pirinač", "Heljdine nudle sa edamameom, povrćem i sosom od đumbira"],
    ["Fritata sa krompirom i paprikom, mus od lososa i zelena salata", "Oslić sa sosom od pečuraka i estragona, uz pire od šargarepe i heljdu", "Tortilja sa falafelom, salatom od kupusa i jogurt dipom"],
    ["Bejgl sa musom od jaja, pečenom paprikom i musom od sira", "Gambori u sosu od belog luka, uz pire od brokolija i pečeni batat", "Halumi sa kinoom, pečenim povrćem i čimičuri salsom"],
]

# Fish alternative: doručak, ručak, večera
FISH_ALT = [
    # 1. nedelja
    ["Integralni hleb sa namazom od tune, paradajzom i krastavcem", "Oslić sa pirinčem i salatom", "Leblebija sa kus kusom i salatom"],
    ["Proja sa sirom i jogurtom", "Tuna sa krompirom i blitvom", "Halumi sa pirinčem i salatom"],
    ["Kajgana sa sirom i paradajzom, uz integralni hleb", "Brancin sa krompirom i blitvom", "Falafel sa pirinčem i salatom"],
    ["Integralni hleb sa sardinom i povrćem", "Pastrmka sa krompirom i blitvom", "Halumi sa pečenim krompirom i salatom"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Losos sa pirinčem i salatom", "Leblebija sa pirinčem i povrćem"],
    ["Omlet sa sirom i povrćem, uz integralni hleb", "Orada sa pečenim krompirom i salatom", "Falafel sa kus kusom i povrćem"],
    ["Integralni hleb sa namazom od tune i povrćem", "Losos sa pirinčem i salatom", "Halumi u lepinji sa salatom i caciki"],
    # 2. nedelja
    ["Integralni hleb sa namazom od tune i povrćem", "Oslić sa pirinčem i salatom", "Leblebija sa pirinčem i salatom"],
    ["Proja sa sirom i jogurtom", "Losos sa pirinčem i salatom", "Halumi sa pirinčem i povrćem"],
    ["Integralni hleb sa sardinom, paradajzom i lukom", "Brancin sa krompirom i blitvom", "Falafel sa pečenim krompirom i salatom"],
    ["Kajgana sa sirom i paradajzom, uz integralni hleb", "Tuna sa krompirom i blitvom", "Leblebija sa pirinčem i povrćem"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Pastrmka sa krompirom i blitvom", "Pasulj sa kus kusom i salatom"],
    ["Integralni hleb sa namazom od tune i povrćem", "Oslić sa pirinčem i boranijom", "Halumi sa pirinčem i salatom"],
    ["Proja sa sirom i jogurtom", "Losos sa pečenim krompirom i salatom", "Halumi sa kus kusom i salatom"],
    # 3. nedelja
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Orada sa krompirom i blitvom", "Halumi sa pirinčem i povrćem"],
    ["Omlet sa sirom i paprikom, uz integralni hleb", "Tuna sa pečenim krompirom i salatom", "Leblebija sa pirinčem i salatom"],
    ["Proja sa sirom i jogurtom", "Pastrmka sa pirinčem i blitvom", "Halumi u lepinji sa salatom"],
    ["Integralni hleb sa sardinom i povrćem", "Losos sa pirinčem i salatom", "Falafel sa pirinčem i salatom"],
    ["Integralni hleb sa namazom od tune i povrćem", "Oslić sa krompirom i blitvom", "Leblebija sa pečenim krompirom i salatom"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Brancin sa pirinčem i salatom", "Halumi sa pirinčem i salatom"],
    ["Integralni hleb sa sardinom, paradajzom i lukom", "Tuna sa pirinčem i salatom", "Leblebija sa pirinčem i grilovanim povrćem"],
]

# Vegetarijanski i vegan: doručak vegetarijanski, doručak vegan, ručak, večera[, večera vegan]
VEG = [
    # 1. nedelja
    ["Otvoreni sendvič na hlebu od kiselog testa sa musom od jaja, musom od sira i krastavcem", "Ovsena kaša na bademovom mleku sa bananom, kikiriki puterom i biljnim proteinom", "Kuglice od leblebije u sosu od sušenog paradajza, uz pire od karfiola i integralni pirinač", "Činija sa pečenim tofuom, batatom, crvenim kupusom i tahini dipom"],
    ["Kajgana sa musom od sira, pečenim paradajzom i integralnim hlepčićem", "Posna proja sa tofu kajganom, pečenom paprikom i avokadom", "Sejtan sa sosom od zelenog bibera, uz pire od pečene šargarepe i bulgur", "Tortilja sa pasuljem, pečenom paprikom i salsom od kukuruza"],
    ["Ovsena kaša sa borovnicama, bademom i grčkim jogurtom", "Posne ovsene palačinke sa kremom od kikiriki putera i bananom", "Pečeni tofu sa sosom od limuna i kapara, uz pire od brokolija i kinou", "Falafel sa kus kusom, pečenom cveklom i tahini dipom"],
    ["Tortilja sa kajganom, musom od sira, salatom i začinjenim majonezom", "Otvoreni sendvič sa tofu kajganom, kremom od avokada i pečenim paradajzom", "Sojini medaljoni sa sosom od senfa, uz pire od bundeve i orzo sa spanaćem", "Leblebija na kineski način sa brokolijem, paprikom i jasmin pirinčem"],
    ["Bejgl sa salatom od jaja, rukolom i krastavcem", "Bejgl sa posnim namazom od indijskog oraha, krastavcem i rukolom", "Kuglice od pasulja sa zelenim sosom od začinskog bilja, uz pire od krompira i pečenu šargarepu", "Halumi sa bulgurom, pečenom bundevom, narom i jogurt dipom od mente", "Činija sa sočivom, bulgurom, pečenom bundevom i tahini dipom"],
    ["Ovsena pita sa tikvicama i šargarepom, mus od sira i kuvano jaje", "Posna ovsena pita sa tikvicama i šargarepom, uz hrskavu leblebiju i zelenu salatu", "Sejtan sa sosom od šumskih pečuraka, uz pire od batata i basmati pirinač", "Heljdine nudle sa tofuom, kineskim kupusom i susamom"],
    ["Fritata sa batatom i brokolijem, uz mus od sira i zelenu salatu", "Fritata od leblebijinog brašna sa krompirom i spanaćem, uz zelenu salatu", "Stroganov od pečuraka i sojinih ljuspica sa pireom od krompira", "Pljeskavice od sočiva sa kinoom, pečenim povrćem i dipom od krastavca"],
    # 2. nedelja
    ["Kajgana sa musom od sira, spanaćem i hlebom od kiselog testa", "Posna kukuruzna pita sa spanaćem, uz tofu kajganu", "Sejtan sa tamnim sosom od povrća, uz pire od krompira i pečenu šargarepu", "Tortilja sa sojinim ljuspicama na meksički način, kukuruzom i salsom od paradajza"],
    ["Tramezzino sa salatom od jaja, krastavcem i musom od sira", "Ovsena kaša na ovsenom mleku sa jabukom, cimetom, orasima i biljnim proteinom", "Paprikaš od sočiva i bukovača sa pireom od krompira", "Leblebija na marokanski način sa kus kusom, pečenom šargarepom i dipom od mente"],
    ["Kukuruzna pita sa prazilukom, mus od sira i kuvano jaje", "Posne ovsene palačinke sa kremom od lešnika i malinom", "Tofu sa sosom od pomorandže, uz pire od celera i jasmin pirinač", "Činija sa pasuljem, bulgurom, pečenim povrćem i tahini dipom"],
    ["Ovsena kaša sa bananom, kikiriki puterom i grčkim jogurtom", "Burito sa tofu kajganom, kukuruzom i avokadom", "Kuglice od leblebije u sosu od paradajza i bosiljka, uz pire od karfiola i orzo", "Sejtan na kineski način sa pirinčanim nudlama, paprikom i susamom"],
    ["Fritata sa krompirom i tikvicama, mus od sira i zelena salata", "Otvoreni sendvič sa kremom od avokada, pečenim pečurkama i posnim namazom od indijskog oraha", "Ćufte od zelenog sočiva sa sosom od limuna, uz pire od batata i integralni pirinač", "Tofu sa kinoom, pečenim povrćem i salsom od paradajza"],
    ["Bejgl sa salatom od jaja, krastavcem i rukolom", "Posni bejgl sa namazom od indijskog oraha, krastavcem i rukolom", "Gulaš od sojinih ljuspica i povrća sa pireom od krompira", "Tortilja sa falafelom, krastavcem i tahini dipom"],
    ["Tortilja sa salatom od jaja, musom od sira i zelenom salatom", "Fritata od leblebijinog brašna sa krompirom i paprikom, uz zelenu salatu", "Sejtan sa sosom od majkine dušice i limuna, uz pire od bundeve i bulgur", "Činija sa tofuom, basmati pirinčem, brokolijem i dipom od senfa"],
    # 3. nedelja
    ["Ovsena pita sa brokolijem, mus od sira i kuvano jaje", "Ovsena kaša sa kakaom, malinom i biljnim proteinom", "Sejtan u sosu od šumskih pečuraka, uz pire od celera i pečeni krompir", "Pirinčane nudle sa tofuom, šargarepom i kikiriki sosom"],
    ["Ovsena kaša sa kakaom, malinom i grčkim jogurtom", "Bejgl sa tofu kajganom, paprikom i avokadom", "Kari od leblebije i spanaća, uz pire od batata i kinou", "Tortilja sa pasuljem, pečenom paprikom i dipom od vlašca"],
    ["Kajgana sa pečurkama, musom od sira i hlebom od kiselog testa", "Otvoreni sendvič sa kremom od avokada, pečenim paradajzom i posnim namazom od indijskog oraha", "Tofu sa sosom od mirođije, uz pire od brokolija i pečeni krompir", "Pljeskavice od sočiva i povrća sa kinoom i dipom od pečene paprike"],
    ["Engleski mafin sa kajganom, sirom i rukolom", "Posna ovsena pita sa brokolijem i pečurkama, uz biljni jogurt i semenke", "Sejtan sa sosom od pečene paprike, uz pire od karfiola i kus kus", "Činija sa falafelom, pečenim batatom, kupus salatom i tahini dipom"],
    ["Tortilja sa salatom od jaja, musom od sira i zelenom salatom", "Posne ovsene palačinke sa bananom i kremom od kikiriki putera", "Ćufte od sojinih ljuspica u sosu od paradajza, uz pire od celera i integralni pirinač", "Heljdine nudle sa povrćem, hrskavom leblebijom i sosom od đumbira"],
    ["Fritata sa krompirom i paprikom, mus od sira i zelena salata", "Fritata od leblebijinog brašna sa krompirom i paprikom, uz zelenu salatu", "Kuglice od pasulja sa sosom od pečuraka, uz pire od šargarepe i heljdu", "Tortilja sa sejtanom, salatom od kupusa i dipom od mente"],
    ["Bejgl sa musom od jaja, pečenom paprikom i rukolom", "Bejgl sa kremom od avokada, pečenom paprikom i namazom od indijskog oraha", "Gulaš od sočiva i povrća, uz pire od brokolija i pečeni batat", "Tofu sa kinoom, pečenim povrćem i čimičuri salsom"],
]

# Vegetarijanski i vegan alternative: doručak vegetarijanski, doručak vegan, ručak, večera (večera zajednička)
VEG_ALT = [
    # 1. nedelja
    ["Proja sa sirom i jogurtom", "Posna proja sa ajvarom i pečenom paprikom", "Kuglice od sočiva sa pirinčem i salatom", "Sejtan sa kus kusom i salatom"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Integralni hleb sa ajvarom, pečenim pečurkama i povrćem", "Tofu sa pirinčem i salatom", "Leblebija sa pirinčem i salatom"],
    ["Kajgana sa sirom i paradajzom, uz integralni hleb", "Posna ovsena kaša sa jabukom i orasima", "Sejtan sa pečenim krompirom i salatom", "Pljeskavica od sočiva u lepinji sa salatom i ajvarom"],
    ["Proja sa sirom i jogurtom", "Posna proja sa ajvarom i pečenom paprikom", "Kuglice od sočiva sa pečenim krompirom i salatom", "Pasulj sa pirinčem i povrćem"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Posna ovsena kaša sa šljivama i orasima", "Tofu sa pirinčem i salatom", "Leblebija sa pirinčem i povrćem"],
    ["Omlet sa povrćem, uz integralni hleb i jogurt", "Integralni hleb sa ajvarom, pečenim pečurkama i povrćem", "Kuglice od leblebije sa pečenim krompirom i salatom", "Sočivo sa kus kusom i povrćem"],
    ["Proja sa sirom i jogurtom", "Posna ovsena kaša sa jabukom i orasima", "Sejtan sa pirinčem i povrćem", "Falafel u lepinji sa salatom"],
    # 2. nedelja
    ["Proja sa sirom i jogurtom", "Integralni hleb sa ajvarom, pečenim pečurkama i povrćem", "Leblebija sa pirinčem i salatom", "Pasulj sa pirinčem i povrćem"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Posna proja sa ajvarom i pečenom paprikom", "Sejtan sa pirinčem i povrćem", "Tofu sa pirinčem i salatom"],
    ["Kajgana sa paradajzom i paprikom, uz integralni hleb", "Posna ovsena kaša sa šljivama i orasima", "Sejtan sa pečenim krompirom i salatom", "Leblebija sa pečenim krompirom i salatom"],
    ["Omlet sa sirom i povrćem, uz integralni hleb", "Integralni hleb sa ajvarom, pečenim pečurkama i povrćem", "Kuglice od sočiva sa pečenim krompirom i salatom", "Tofu sa pirinčem i povrćem"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Posna ovsena kaša sa jabukom i orasima", "Kuglice od pasulja sa pirinčem i salatom", "Sejtan sa kus kusom i salatom"],
    ["Proja sa sirom i jogurtom", "Posna proja sa ajvarom i pečenom paprikom", "Sejtan sa pirinčem i povrćem", "Pljeskavica od sočiva sa pirinčem i salatom"],
    ["Kuvana jaja sa sirom, paradajzom i integralnim hlebom", "Posna ovsena kaša sa šljivama i orasima", "Leblebija sa pečenim krompirom i salatom", "Pasulj sa kus kusom i brokolijem"],
    # 3. nedelja
    ["Proja sa sirom i jogurtom", "Integralni hleb sa ajvarom, pečenim pečurkama i povrćem", "Leblebija sa kus kusom i salatom", "Pasulj sa pirinčem i povrćem"],
    ["Kajgana sa sirom i paradajzom, uz integralni hleb", "Posna proja sa ajvarom i pečenom paprikom", "Tofu sa pirinčem i spanaćem", "Sočivo sa pirinčem i salatom"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Posna ovsena kaša sa jabukom i orasima", "Sejtan sa pirinčem i salatom", "Falafel u lepinji sa salatom"],
    ["Proja sa sirom i jogurtom", "Integralni hleb sa ajvarom, pečenim pečurkama i povrćem", "Tofu sa pirinčem i salatom", "Pljeskavica od pasulja u lepinji sa salatom i ajvarom"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Posna proja sa ajvarom i pečenom paprikom", "Sejtan sa pečenim krompirom i salatom", "Sočivo sa kus kusom i povrćem"],
    ["Proja sa sirom i jogurtom", "Posna ovsena kaša sa šljivama i orasima", "Kuglice od leblebije sa pirinčem i salatom", "Tofu sa pirinčem i salatom"],
    ["Integralni hleb sa mladim sirom, ajvarom i povrćem", "Posna ovsena kaša sa jabukom i orasima", "Sejtan sa pirinčem i povrćem", "Leblebija sa pirinčem i grilovanim povrćem"],
]


MENUS = ['Balance', 'Fish', 'Vegetarijanski', 'Vegan', 'Posno']


def dish(name, posno=False, alt=None):
    if name.endswith(' ' + P):
        name, posno = name[:-len(P) - 1], True
    # "Posni/Posna/Posne ..." u nazivu je posno jelo (kao na sajtu do sada)
    return {'jelo': name, 'posno': posno or name.lower().startswith('posn'), 'alt': alt}


def main():
    assert all(len(x) == 21 for x in (BALANCE, BALANCE_ALT, POSNO, POSNO_ALT, FISH, FISH_ALT, VEG, VEG_ALT))
    start = datetime.date(2026, 11, 30)
    dates = [(start + datetime.timedelta(days=i)).isoformat() for i in range(21)]

    def day(names, alts, posno=False):
        # names: doručak, užina, ručak, večera (užina može biti već gotov dict); alts: doručak, ručak, večera
        d, u, r, v = names
        da, ra, va = alts
        return [dish(d, posno, da), u if isinstance(u, dict) else dish(u, posno), dish(r, posno, ra), dish(v, posno, va)]

    bal = [day(BALANCE[i], BALANCE_ALT[i]) for i in range(21)]
    # sve u posnom meniju je posno
    pos = [day([POSNO[i][0], dict(bal[i][1], posno=True) if POSNO[i][1] == B else POSNO[i][1], POSNO[i][2], POSNO[i][3]], POSNO_ALT[i], True)
           for i in range(21)]
    fish = [day([d, bal[i][1], r, v], FISH_ALT[i]) for i, (d, r, v) in enumerate(FISH)]
    veg, vegan = [], []
    for i, row in enumerate(VEG):
        dv, dvg, r, v = row[:4]
        vv = row[4] if len(row) > 4 else v
        av, avg, ar, avc = VEG_ALT[i]
        veg.append(day([dv, bal[i][1], r, v], [av, ar, avc]))
        vegan.append(day([dvg, pos[i][1], r, vv], [avg, ar, avc]))
    out = {
        'period': '2026-11-30/2026-12-20',
        'izvor': 'Nutribox_jelovnik_30.11-20.12.2026_2.pdf i Nutribox_osnovno_i_alternativa_30.11-20.12.2026_3.pdf (Vuksan Vasić, 03.12.2026); bez kcal i makroa po jelu',
        'datumi': dates,
        'meniji': MENUS,
        'obroci': ['Doručak', 'Užina', 'Ručak', 'Večera'],
        'sejk_uz_uzinu': ['Fish', 'Vegetarijanski', 'Vegan'],
        'm': {'Balance': bal, 'Fish': fish, 'Vegetarijanski': veg, 'Vegan': vegan, 'Posno': pos},
    }
    p = repo / 'jelovnik' / 'jelovnik-2026-11-30.json'
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    names = {d['jelo'] for m in out['m'].values() for dd in m for d in dd}
    alts = {d['alt'] for m in out['m'].values() for dd in m for d in dd if d['alt']}
    print('ok', p.relative_to(repo), len(names), 'unique dishes,', len(alts), 'unique alternatives')


if __name__ == '__main__':
    main()
