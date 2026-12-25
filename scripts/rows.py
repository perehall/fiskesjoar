import json,sys
from urllib.parse import quote
A,G,Z,M,L,S,B,R='abborre gädda gös mört lake sik braxen regnbåge'.split()
LST='https://www.lansstyrelsen.se/sodermanland/djur/fiske/fiskeregler-och-sportfiske.html';GU='https://catalog.lansstyrelsen.se/store/32/resource/2016__9'
I='https://www.ifiske.se/fiske-'
rows=[]
def r(id,namn,ids,typ,arter,pris,not_,kort,kalla):rows.append(dict(id=id,namn=namn,ids=ids.split(),typ=typ,arter=arter,pris=pris,info=not_,kort=kort,kalla=kalla))
r('malaren','Mälaren','64dd5867-d40d','fritt',[Z],'','Fritt fiske med handredskap enligt Länsstyrelsens fiskeguide. Trolling, dragrodd, ismete och angelfiske ingår inte. ','',GU)
r('hjalmaren','Hjälmaren','efa64b8f-2424','fritt',[Z],'','Fritt fiske med handredskap enligt Länsstyrelsens fiskeguide. Trolling, dragrodd, ismete och angelfiske ingår inte. ','',GU)
for i,n,k in [('taljasjon','Taljasjön','e108cce1-aadf'),('gardsjon','Gårdsjön','142239a5-b01d')]:
    r(i,n,k,'fritt',[A,B,G,Z,M],'','Fritt handredskapsfiske på kommunens vatten enligt Länsstyrelsens fiskeguide. Andra delar av sjön kan ha andra regler.','',GU)
r('baven','Båven','43c99a04-d23d a7110a75-8ce8 901a71a0-645f','kort',[A,G,Z,B,M,L,S,'sutare'],'Dygn 50 kr, vecka 100 kr, år 300 kr','Priserna gäller bara Norra Båven (Sparreholm), en mindre del av sjön. Resten har andra upplåtare.',I+'baven-norra.htm',LST)
r('nedingen','Nedingen','92f05335-6402','kort',[A,G,Z,B,M,L,'sutare'],'Dag 100 kr, vecka 250 kr, år 400 kr','Under 18 år fiskar gratis tillsammans med vuxen eller kortinnehavare.',I+'nedingen.htm',I+'nedingen.htm')
r('vadsbrosjon','Vadsbrosjön','216e17e8-6224','kort',[A,G,Z,B,M,L,'sutare'],'Dag 50 kr, vecka 150 kr, år 250 kr','Barn och unga fiskar gratis (under 15 år enligt den svenska texten).',I+'vadsbrosjon-belagen-i-flens-kommun-ca-1-mil-s-om-flen.htm',I+'vadsbrosjon-belagen-i-flens-kommun-ca-1-mil-s-om-flen.htm')
r('yngaren','Yngaren och Mäskaren','b5d32bd9-ccd8 6fe8b66c-888b','kort',[A,G,Z,B,M,L,S],'Dygn 175 kr, 3 dygn 300 kr, år 700 kr','Under 16 år fiskar gratis tillsammans med målsman eller kortinnehavare.',I+'yngarens-o-maskarens.htm',I+'yngarens-o-maskarens.htm')
for i,n,k in [('klammingen','Klämmingen','9cada1e8-c19e'),('frosjon','Frösjön','20a6a2b6-9fa2')]:
    r(i,n,k,'kort',[A,G,Z,M,S,'sutare'],'Dygn 75 kr, vecka 200 kr, år 625 kr','Samma fiskekort gäller i Klämmingen, Frösjön och Lillsjön. Årskort för ungdom kostar 75 kr.',I+'gnestaortens-fvof.htm',I+'gnestaortens-fvof.htm')
r('aspen','Aspen','03aceb81-6f22','kort',[A,G,M,L],'2 dygn 100 kr, år 300 kr','Till och med 17 år fiskar gratis tillsammans med vuxen eller kortinnehavare.',I+'aspen.htm',I+'aspen.htm')
r('oljaren','Öljaren','4d893688-7b5d','kort',[A,G,Z,M],'Dag 100 kr, år 350 kr, familj 450 kr','',I+'oljarens-fvof-oljaren.htm',I+'oljarens-fvof-oljaren.htm')
r('kolsnaren','Kolsnaren','6481eea9-9f2d 04777275-4a32','kort',[A,G,Z,M],'År 400 kr, trolling ett dygn 100 kr','Bara elmotor är tillåten. Kortet gäller i både Kolsnaren och Viren.',I+'kolsnaren-och-viren.htm',I+'kolsnaren-och-viren.htm')
r('viren','Viren','143a7bbc-60bf','kort',[A,G,Z,M],'År 400 kr, trolling ett dygn 100 kr','Bara elmotor är tillåten. Kortet gäller i både Kolsnaren och Viren.',I+'kolsnaren-och-viren.htm',I+'kolsnaren-och-viren.htm')
r('tisnaren','Tisnaren','b99fba68-169e','kort',[A,G,Z,B,M,L,S,'sutare'],'Dygn 60 kr, vecka 250 kr, år 700 kr','Priserna är från Tisnaren Västra, som förvaltar västra delen av sjön.',I+'tisnaren.htm',I+'tisnaren.htm')
r('ekebysjon','Ekebysjön','a61867fd-cf89','kort',[A,G,Z,B,M,'sutare'],'Dygn 250 kr, ungdom 125 kr','Till och med 13 år fiskar gratis tillsammans med vuxen eller kortinnehavare.',I+'ekebysjon.htm',I+'ekebysjon.htm')
r('uttersjon','Uttersjön','46ce9622-592e','kort',[A,G,R,M,'sutare'],'Dag 200 kr','Korten säljs bara via iFiske. Under 14 år gratis tillsammans med vuxen som har kort.',I+'uttersjon.htm',I+'uttersjon.htm')
AK='https://akersfiske.se/fiskekortsforsaljning/'
for i,n,k in [('holmsjon','Holmsjön (Åker)','fdf0f99c-c654'),('algsjon','Älgsjön (Åker)','7d343c22-3683'),('tallsjon','Tallsjön (Åker)','7de92a43-46e1')]:
    r(i,n,k,'kort',[R,'röding'],'Dygn 200 kr','Ädelfiskevatten. Högst två ädelfiskar per kort och ett spö. Fiske från båt är inte tillåtet.',AK,'https://akersfiske.se/regler/')
for i,n,k,x in [('visnaren','Visnaren','bee2b7c9-0437',''),('goksjon','Göksjön','18503354-98e9','Kortet gäller bara en del av sjön. '),('millsjon','Millsjön','0e0d7d4e-2c0c','Kortet gäller bara en del av sjön. ')]:
    r(i,n,k,'kort',[],'Gröna årskortet 150 kr',x+'Säljs av Åkers Fiske. Arter saknas i källan.',AK,'https://akersfiske.se/fiskekorts-priser/')
V='https://vingaker.se/visit-vingaker/se--gora/friluftsliv-och-motion/sjoar-och-fiske'
for i,n,k,x in [('gravsjon','Grävsjön','77888609-a7a0',''),('kullasjon','Kullasjön','061e63ab-2125',''),('olangen','Ölången','a5d37720-59a4',''),('hogsjon','Högsjön','39fa1877-9447','Bara vinterfiske enligt fiskeguiden. ')]:
    r(i,n,k,'kort',[A,G,Z,L,M,S],'',x+'Arterna är angivna gemensamt för sjöarna kring Högsjö, inte per sjö.',V,GU)
for i,n,k in [('djulosjon','Djulösjön','188987ad-75d3'),('backasjon','Backasjön','56098d1d-80a3'),('duveholmssjon','Duveholmssjön','56c237d7-9b74')]:
    r(i,n,k,'kort',[A,B,G,Z,M],'','Fiskekort hos turistbyrån i Katrineholm enligt Länsstyrelsens fiskeguide. Kontrollera att försäljningen finns kvar.','',GU)
r('regnaren','Regnaren och Ålsjön','78b442ab-6815 cfa986f1-efcd','kort',[G,Z],'','Ligger strax utanför länsgränsen. Kortet betalas med Swish eller hos ombud.','https://regnaren-alsjonfiske.se/','https://regnaren-alsjonfiske.se/')
r('navsjon','Nävsjön','5a9afa35-6c36','kort',[R,G,A,'sutare'],'Fiskekort 200 kr, familjekort 220 kr','Regnbåge sätts in löpande under den isfria tiden. Även vitfisk finns. Högst 3 fiskar per person, ekolod är inte tillåtet. Båt hyrs för 180 kr per dag.','https://www.navsjon.nu/regler/','https://www.navsjon.nu/om-navsjon/')
r('ljusgryten','Ljusgryten','1474768f-f286','kort',[],'','Listad som fiskevatten av Länsstyrelsen. Se föreningens sida för regler och kort.','http://www.forssjofvf.se/kontakt/ljusgryten/',LST)
for i,n,k in [('storsjon','Storsjön (Ericsberg)','038f1acc-3523'),('honstorpasjon','Hönstorpasjön','9b25d3c0-c127')]:
    r(i,n,k,'kort',[],'Halvår 250 kr, år 400 kr','Korten säljs på Ericsbergs gårdskontor. Extra vatten kostar mer. Arter saknas i källan.','http://www.ericsberg.se/jakt_fiske/fiske/','http://www.ericsberg.se/jakt_fiske/fiske/')
def o(id,namn,ids,fv,arter=[],x=''):
    r(id,namn,ids,'omrade',arter,'','Ligger i '+fv.strip()+' enligt Länsstyrelsen, men källan säger inte om allmänheten får köpa fiskekort. Fråga föreningen först.'+x,'','https://fiskekartan.se/?fv='+quote(fv)+'&sp=false')
o('marsjon','Marsjön','60018e77-a9f3','Marsjöns fvof')
o('asten','Åsten','27cd86e7-f237','Henarens fvof')
for i,n,k in [('nasnaren','Näsnaren','48f93eae-0c9a'),('halvetten','Hålvetten','60509f1d-5d3f'),('stensjon','Stensjön','492999d6-6f50'),('malmsjon','Malmsjön','3b94fb7d-12f7')]: o(i,n,k,'Hålvetten, Näsnaren, Stensjön, Malmsjön fvof')
o('finningesjon','Finningesjön','40cffee1-33ab','Högsjön m fl sjöars fvof')
G10='https://www.lansstyrelsen.se/download/18.6ae610001636c9c68e53120f/1529314056337/Fiskeguide%202010.pdf'
NK='https://www.naturkartan.se/en/sodermanlands-lan/';VF='https://www.visitflen.se/en/experience/fishing'
OLD='Fiskekort såldes enligt Länsstyrelsens fiskeguide från 2010. Kontrollera att det stämmer i dag.'
r('ostersjon','Östersjön','','fritt',[A,B,G,Z,'havsöring',L,S,'strömming'],'','Fritt fiske med handredskap längs kusten. Vissa enskilda vatten i skärgården kan kräva tillstånd. Allt fiske är förbjudet 1 april till 1 november i Strandstuviken och Snäckviken mellan Nyköping och Oxelösund, enligt fiskeguiden.','','https://www.lansstyrelsen.se/sodermanland/djur/fiske.html')
r('rundbosjon','Rundbosjön','b7c93862-1d4e','fritt',[A,G,Z],'','Fisket är gratis enligt Naturkartan. Se reglerna hos Nynäs slott.','http://www.nynasslott.se',NK+'rundbosjon')
r('trobbofjarden','Trobbofjärden','da203512-63e8','fritt',[A,G,Z],'','Fritt fiske från land enligt Naturkartan.','http://www.nynasslott.se',NK+'trobbofjarden')
r('sibbofjarden','Sibbofjärden','0c388097-c9c2','kort',[A,G,Z],'','Tillstånd krävs. Dagkort gäller bara tillsammans med hyrd båt eller guidad tur.','http://www.skargardsguiderna.se/',NK+'sibbofjarden')
r('likstammen','Likstammen','28013365-106f','kort',[A,G],'','Fiskekort via Öster Malma. Under 12 år fiskar på vårdnadshavares kort.','https://www.ostermalma.se',NK+'likstammen')
r('malmasjon','Malmasjön','0f776387-01e9','kort',[A,G,Z,M],'','Fiskekort via Öster Malma. Under 12 år fiskar på vårdnadshavares kort.','https://www.ostermalma.se',NK+'malmasjon')
r('balsjon','Bålsjön','fdaa4b2b-a559','kort',[A,G],'','Fiskekort säljs hos Handlarn i Jönåker.','',NK+'balsjon')
ST=NK+'dammkarret-skiren-stavsjon-virlangen-bjornsjon-och-lovsjon'
for i,n,k,a,x in [('virlangen','Virlången','f7d6a84a-ad40',[A,G,Z,L],''),('stavsjon','Stavsjön','423a1a43-eb26',[A,G,Z,L],''),('skiren','Skiren','e288e91a-207a',[A,G,Z,L],''),('dammkarret','Dammkärret','3fd8a244-4adf',[],''),('bjornsjon','Björnsjön','12dfe45f-42a6',[],'Kortet gäller bara en del av sjön. '),('lovsjon','Lövsjön','43f9b6be-6a99',[],'Kortet gäller bara en del av sjön. ')]:
    r(i,n,k,'kort',a,'',x+'Ett gemensamt fiskekort för sjöarna kring Stavsjö säljs på Stavsjö Krog & Kafé.','',ST)
r('forssjosjon','Forssjösjön','75726837-372c','kort',[],'','Kort från Forssjö fiskevårdsförening. Bara ett kastspö åt gången. Under 18 år gratis med betalande vårdnadshavare.','http://www.forssjofvf.se/',NK+'forssjosjon')
r('jungfrun','Jungfrun','05db87fc-0cc4','kort',[R,'öring'],'','Utplanterad fisk, öppet 1 maj till 31 oktober. Kort via iFiske eller turistinformationen i Katrineholm.','http://www.bigsalmon.se/jungfrun/',NK+'jungfrun-2')
r('nashultasjon','Näshultasjön','34c78053-74d3','kort',[A,G,Z],'','Kort säljs av Näshultasjöns samfällighetsförening.','https://nashultafiske.se','https://nashulta.se/upptack/batplatser-och-fiske')
r('langhalsen','Långhalsen','5a5df581-b6ba 03d58f9b-88b7 ab4875e1-c373','kort',[A,G,Z,B,M,L,'sutare'],'','Sjön är uppdelad i fiskevårdsområden och privata vatten. Kontrollera vilket kort som gäller där du vill fiska.',I+'norra-nykopingsan.htm','https://blackstavingard.se/aktiviteter-fiske')
r('mellosasjon','Mellösasjön','2fbcb743-5a3e','kort',[A,G],'Dag 25 kr, månad 50 kr, år 150 kr','Fiskebrygga finns. Priserna är från Visit Flen och kan vara gamla.','https://www.mellosa.nu/2018/09/29/mellosa-fiskevardsforening',VF)
r('orrhammaren','Orrhammaren','8560363e-1c12','kort',[A,G],'Dag 25 kr, månad 50 kr, år 150 kr','Källorna går isär: Visit Flen anger fiskekort, medan Länsstyrelsens fiskeguide anger fritt handredskapsfiske på kommunens vatten. Räkna med att kort krävs.','http://www.malbyhumledal.se/fiske',VF)
r('valdemaren','Valdemaren','36ef5f69-a969','kort',[A,G,Z],'',OLD,'',G10)
r('yngern','Yngern','52b66bb7-c887','kort',[A,G,B],'Dygn 100 kr, vecka 200 kr, år 450 kr','Priserna gäller Sportfiskekortet Stockholm.',I+'yngern.htm',I+'yngern.htm')
r('lidsjon','Lidsjön','ac16ac63-b542','kort',[A,G,Z,L],'',OLD,'',G10)
r('henaren','Henaren','d226c678-52a9','kort',[A,G,Z,'sutare'],'',OLD,'',G10)
r('kvarnsjon','Kvarnsjön','e708b6ae-a7e8','kort',[A,G,Z,'sutare'],'',OLD,'',G10)
r('nykopingsan','Nyköpingsån','','kort',[A,G,Z,B,M,'havsöring','lax','id'],'Dag från 45 kr (zon 1), alla zoner 245 kr','Zoner med olika kort. Fiske efter lax och öring är förbjudet 15 september till 31 december i zon 1, och då är allt fiske förbjudet i zon 2 till 4. Nattförbud kl. 2 till 5.',I+'nykopingsan.htm',I+'nykopingsan.htm')
r('norranykopingsan','Norra Nyköpingsån','','kort',[A,G,Z,B,M,L,'havsöring','lax','sutare'],'','Omfattar ån norr om Nyköping och en del av Långhalsen.',I+'norra-nykopingsan.htm',I+'norra-nykopingsan.htm')
r('trosaan','Trosaån','','kort',[A,G,Z,B,M,L,'havsöring','id'],'Dag 150 kr, säsong 1 000 kr','Säsong 1 januari till 14 september. All fisk ska släppas tillbaka. Unga till och med 19 år hämtar ett gratis ungdomskort.',I+'trosaan.htm',I+'trosaan.htm')
r('svartaan','Svärtaån nedre','','kort',[A,G,Z,M,'id','sutare'],'','En kort sträcka på cirka 280 meter. Ån är stängd 1 januari till 31 mars. Fiske bara från östra sidan.',I+'svartaan-nedre.htm',I+'svartaan-nedre.htm')
r('eskilstunaan','Eskilstunaån och Torshällaån','','fritt',[A,G,B,M,R,'öring','sutare'],'','Gratis på stora delar av ån. Fiskekort kan krävas på vissa sträckor, och i Torshällaån är allt fiske förbjudet delar av året.','https://www.eskilstuna.se/kultur-och-fritid/idrott-motion-och-friluftsliv/fiske/fredade-perioder-i-torshalla','https://visiteskilstuna.se/eng/visiteskilstuna.se/see--do/nature/fishing')

# Arter: fullständigare listor än i huvudkällan. Ål och mal är fridlysta eller har fiskeförbud och tas inte med.
N,SA,RU,BJ,LO,GE,SU='nors sarv ruda björkna löja gers sutare'.split()
FG='https://www.lansstyrelsen.se/download/18.6ae610001636c9c68e53120f/1529314056337/Fiskeguide%202010.pdf'
BR='https://www.lansstyrelsen.se/download/18.6ae610001636c9c68e531561/1529317579741/Fiskebroschyr.pdf'
SG='https://sportfiskeguide.se/old_/spfguide/eng/water/akerskro.htm';F='https://fishbrain.com/fishing-waters/'
FI='Arterna kommer från sportfiskares fångstrapporter, så fler arter kan finnas.'
AR={
 'malaren':([A,G,Z,L,S,'siklöja','asp',B,BJ,M,LO,GE,N,SU,'öring','lax'],'https://pub.epsilon.slu.se/id/document/12297385',''),
 'hjalmaren':([A,G,Z,L,S,'asp',B,BJ,'faren',M,LO,GE,N,SU,RU,SA],FG,''),
 'baven':([A,G,Z,L,S,B,BJ,M,LO,GE,N,SU,RU,SA,'stensimpa'],I+'baven-norra.htm',''),
 'nedingen':([A,G,Z,L,B,BJ,M,LO,GE,SU,RU,SA],I+'nedingen.htm',''),
 'tisnaren':([A,G,Z,L,S,B,BJ,M,LO,GE,N,SU,RU,SA],I+'tisnaren.htm',''),
 'yngaren':([A,G,Z,L,S,B,M,N],I+'yngarens-o-maskarens.htm',''),
 'klammingen':([A,G,Z,S,B,M,N,SU,RU],I+'gnestaortens-fvof.htm',''),
 'frosjon':([A,G,Z,S,B,M,N,SU,RU],I+'gnestaortens-fvof.htm',''),
 'aspen':([A,G,L,M,RU],I+'aspen.htm',''),
 'ekebysjon':([A,G,Z,B,M,LO,SU,SA],I+'ekebysjon.htm',''),
 'uttersjon':([A,G,R,M,SU,SA],I+'uttersjon.htm',''),
 'kolsnaren':([A,G,Z,L,R,M,SU],I+'kolsnaren-och-viren.htm',''),
 'viren':([A,G,Z,L,R,M,SU],I+'kolsnaren-och-viren.htm',''),
 'oljaren':([A,G,Z,'asp',M],FG,''),
 'regnaren':([A,G,Z],FG,''),
 'visnaren':([A,G,Z],F+'_UvG1AVu/visnaren',FI),
 'goksjon':([A,G,M,R],F+'wmIvKVRM/goksjon',FI),
 'millsjon':([A,G],SG,'Källan anger abborre och gädda för naturvattnen i Åkers kronopark, inte för just den här sjön.'),
 'ljusgryten':([R,'öring'],'https://www.naturkartan.se/en/sodermanlands-lan/ljusgryten','Fisk sätts ut under hela året.'),
 'storsjon':([A],F+'SH5Vh4C8/storsjon',FI),
 'nasnaren':([A,G],F+'DHZ_cqJr/nasnaren',FI),
 'malmsjon':([G],F+'3l4idrIs/malmsjon',FI),
 'lovsjon':([A,G,M],F+'VCImop3j/lovsjon',FI),
 'forssjosjon':([A,G,Z],F+'k_8kfHcS/forssjosjon',FI),
 'asten':([A,G,Z,N,SU],FG,''),
 'henaren':([A,G,Z,N,SU],FG,''),
 'kvarnsjon':([A,G,Z,N,SU],FG,''),
 'orrhammaren':([A,B,G,Z,M],BR,''),
 'mellosasjon':([A,G,Z],FG,''),
 'nykopingsan':([A,G,Z,L,R,'lax','havsöring','id','vimma',B,BJ,M,LO,GE,N,SU,RU,SA],I+'nykopingsan.htm',''),
 'norranykopingsan':([A,G,Z,L,'lax','havsöring','öring',B,M,LO,GE,N,SU,RU,'karp','gräskarp'],I+'norra-nykopingsan.htm',''),
 'trosaan':([A,G,Z,L,'lax','havsöring','öring',R,'id','asp','vimma','stäm',B,BJ,M,LO,GE,N,SU,RU,SA],I+'trosaan.htm',''),
 'svartaan':([A,G,Z,'id','vimma','stäm',B,BJ,M,LO,GE,SU,RU,SA],I+'svartaan-nedre.htm',''),
 'eskilstunaan':([A,G,R,'öring','harr',B,M,SU,SA],BR,''),
}
assert not set(AR)-{x['id'] for x in rows}
for x in rows:
    if x['id'] in AR:
        x['arter'],x['artkalla'],t=AR[x['id']];x['info']=(x['info'].replace('Arter saknas i källan.','').strip()+' '+t).strip()
json.dump(rows,open(sys.argv[1],'w'),ensure_ascii=False)
