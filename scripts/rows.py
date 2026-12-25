import json,sys
from urllib.parse import quote
A,G,Z,M,L,S,B,R='abborre gädda gös mört lake sik braxen regnbåge'.split()
LST='https://www.lansstyrelsen.se/sodermanland/djur/fiske/fiskeregler-och-sportfiske.html';GU='https://catalog.lansstyrelsen.se/store/32/resource/2016__9'
I='https://www.ifiske.se/fiske-'
rows=[]
def r(id,namn,ids,typ,arter,pris,not_,kort,kalla):rows.append(dict(id=id,namn=namn,ids=ids.split(),typ=typ,arter=arter,pris=pris,info=not_,kort=kort,kalla=kalla))
r('malaren','Mälaren','64dd5867-d40d','fritt',[Z],'','Fritt fiske med handredskap enligt Länsstyrelsens fiskeguide. Trolling, dragrodd, ismete och angelfiske ingår inte. Källan anger inte alla arter.','',GU)
r('hjalmaren','Hjälmaren','efa64b8f-2424','fritt',[Z],'','Fritt fiske med handredskap enligt Länsstyrelsens fiskeguide. Trolling, dragrodd, ismete och angelfiske ingår inte. Källan anger inte alla arter.','',GU)
for i,n,k in [('taljasjon','Taljasjön','e108cce1-aadf'),('gardsjon','Gårdsjön','142239a5-b01d'),('orrhammaren','Orrhammaren','8560363e-1c12')]:
    r(i,n,k,'fritt',[A,B,G,Z,M],'','Fritt handredskapsfiske på kommunens vatten enligt Länsstyrelsens fiskeguide. Andra delar av sjön kan ha andra regler.','',GU)
r('baven','Båven','43c99a04-d23d a7110a75-8ce8','kort',[A,G,Z,B,M,L,S,'sutare'],'Dygn 50 kr, vecka 100 kr, år 300 kr','Priserna gäller bara Norra Båven (Sparreholm), en mindre del av sjön. Resten har andra upplåtare.',I+'baven-norra.htm',LST)
r('nedingen','Nedingen','92f05335-6402','kort',[A,G,Z,B,M,L,'sutare'],'Dag 100 kr, vecka 250 kr, år 400 kr','Under 18 år fiskar gratis tillsammans med vuxen eller kortinnehavare.',I+'nedingen.htm',I+'nedingen.htm')
r('vadsbrosjon','Vadsbrosjön','216e17e8-6224','kort',[A,G,Z,B,M,L,'sutare'],'Dag 50 kr, vecka 150 kr, år 250 kr','Barn och unga fiskar gratis (under 15 år enligt den svenska texten).',I+'vadsbrosjon-belagen-i-flens-kommun-ca-1-mil-s-om-flen.htm',I+'vadsbrosjon-belagen-i-flens-kommun-ca-1-mil-s-om-flen.htm')
r('yngaren','Yngaren och Mäskaren','b5d32bd9-ccd8 6fe8b66c-888b','kort',[A,G,Z,B,M,L,S],'Dygn 175 kr, 3 dygn 300 kr, år 700 kr','Under 16 år fiskar gratis tillsammans med målsman eller kortinnehavare.',I+'yngarens-o-maskarens.htm',I+'yngarens-o-maskarens.htm')
for i,n,k in [('klammingen','Klämmingen','9cada1e8-c19e'),('frosjon','Frösjön','20a6a2b6-9fa2')]:
    r(i,n,k,'kort',[A,G,Z,M,S,'sutare'],'Dygn 75 kr, vecka 200 kr, år 625 kr','Samma fiskekort gäller i Klämmingen, Frösjön och Lillsjön. Årskort för ungdom kostar 75 kr.',I+'gnestaortens-fvof.htm',I+'gnestaortens-fvof.htm')
r('aspen','Aspen','03aceb81-6f22','kort',[A,G,M,L],'2 dygn 100 kr, år 300 kr','Till och med 17 år fiskar gratis tillsammans med vuxen eller kortinnehavare.',I+'aspen.htm',I+'aspen.htm')
r('oljaren','Öljaren','4d893688-7b5d','kort',[A,G,Z,M],'Dag 100 kr, år 350 kr, familj 450 kr','',I+'oljarens-fvof-oljaren.htm',I+'oljarens-fvof-oljaren.htm')
r('kolsnaren','Kolsnaren','6481eea9-9f2d','kort',[A,G,Z,M],'År 400 kr, trolling ett dygn 100 kr','Bara elmotor är tillåten. Kortet gäller i både Kolsnaren och Viren.',I+'kolsnaren-och-viren.htm',I+'kolsnaren-och-viren.htm')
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
r('navsjon','Nävsjön','5a9afa35-6c36','kort',[],'','Föreningen har egen webbplats med priser och regler. Arter saknas i källan.','http://navsjon.nu/',LST)
r('ljusgryten','Ljusgryten','1474768f-f286','kort',[],'','Listad som fiskevatten av Länsstyrelsen. Se föreningens sida för regler och kort.','http://www.forssjofvf.se/kontakt/ljusgryten/',LST)
for i,n,k in [('storsjon','Storsjön (Ericsberg)','038f1acc-3523'),('honstorpasjon','Hönstorpasjön','9b25d3c0-c127')]:
    r(i,n,k,'kort',[],'Halvår 250 kr, år 400 kr','Korten säljs på Ericsbergs gårdskontor. Extra vatten kostar mer. Arter saknas i källan.','http://www.ericsberg.se/jakt_fiske/fiske/','http://www.ericsberg.se/jakt_fiske/fiske/')
def o(id,namn,ids,fv,arter=[],x=''):
    r(id,namn,ids,'omrade',arter,'','Ligger i '+fv.strip()+' enligt Länsstyrelsen, men källan säger inte om allmänheten får köpa fiskekort. Fråga föreningen först.'+x,'','https://fiskekartan.se/?fv='+quote(fv)+'&sp=false')
o('marsjon','Marsjön','60018e77-a9f3','Marsjöns fvof')
for i,n,k in [('henaren','Henaren','d226c678-52a9'),('kvarnsjon','Kvarnsjön','e708b6ae-a7e8'),('asten','Åsten','27cd86e7-f237')]: o(i,n,k,'Henarens fvof')
o('lovsjon','Lövsjön','43f9b6be-6a99','Lövsjöns fvof')
for i,n,k in [('nasnaren','Näsnaren','48f93eae-0c9a'),('halvetten','Hålvetten','60509f1d-5d3f'),('stensjon','Stensjön','492999d6-6f50'),('malmsjon','Malmsjön','3b94fb7d-12f7')]: o(i,n,k,'Hålvetten, Näsnaren, Stensjön, Malmsjön fvof')
o('lidsjon','Lidsjön','ac16ac63-b542','Lidsjöns fvof',[A,G,Z])
o('finningesjon','Finningesjön','40cffee1-33ab','Högsjön m fl sjöars fvof')
json.dump(rows,open(sys.argv[1],'w'),ensure_ascii=False)
