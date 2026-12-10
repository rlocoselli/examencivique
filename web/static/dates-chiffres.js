(()=>{
const facts={dates:[
 ['1789','Révolution et Déclaration des droits','La prise de la Bastille a lieu le 14 juillet. La Déclaration des droits de l’homme et du citoyen est adoptée en août.','https://www.vie-publique.fr/files/rapport/pdf/054000247.pdf#page=77'],
 ['1792','Première République','La monarchie est abolie et la République est proclamée en septembre.','https://www.vie-publique.fr/files/rapport/pdf/054000247.pdf#page=77'],
 ['1848','Suffrage universel masculin et abolition','La IIe République instaure le suffrage universel masculin ; l’esclavage est aboli dans les colonies françaises.','https://www.vie-publique.fr/files/rapport/pdf/054000247.pdf#page=72'],
 ['1905','Séparation des Églises et de l’État','La loi du 9 décembre pose le cadre de la laïcité et garantit la liberté de conscience.','https://www.vie-publique.fr/files/fiche_produit/pdf/9782110102898_EX.pdf#page=3'],
 ['1944','Droit de vote des femmes','L’ordonnance du 21 avril accorde aux Françaises le droit de voter et d’être élues.','https://www.vie-publique.fr/files/rapport/pdf/994001430.pdf#page=13'],
 ['1958','Naissance de la Ve République','La Constitution du 4 octobre fonde les institutions actuelles.','https://vie-publique.fr/dossier/267859-les-revisions-de-la-constitution-sous-la-ve-republique'],
 ['14 juillet','Fête nationale','Elle rappelle la prise de la Bastille de 1789 et la Fête de la Fédération de 1790.','https://www.elysee.fr/la-presidence/les-symboles-de-la-republique-francaise-expliques-pour-les-enfants']
],chiffres:[
 ['18 ans','Âge du vote','Un citoyen français peut voter à partir de 18 ans, sous réserve de remplir les conditions électorales.','https://www.service-public.fr/particuliers/actualites/A15421'],
 ['2','Chambres du Parlement','Le Parlement français comprend l’Assemblée nationale et le Sénat.','https://www2.assemblee-nationale.fr/decouvrir-l-assemblee/juniors/enseignants'],
 ['577','Députés','L’Assemblée nationale compte 577 sièges de députés.','https://www2.assemblee-nationale.fr/decouvrir-l-assemblee/juniors/enseignants'],
 ['5 ans','Mandat des députés','La durée normale du mandat des députés est de cinq ans ; une dissolution peut l’écourter.','https://questions.assemblee-nationale.fr/synthese/deputes-groupes-parlementaires/l-election-des-deputes'],
 ['40','Questions à l’examen civique','L’épreuve officielle comporte 40 QCM. Les exercices de ce site sont indépendants.','https://formation-civique.interieur.gouv.fr/examen-civique/informations-g%C3%A9n%C3%A9rales-sur-lexamen-civique/'],
 ['45 min','Durée maximale','L’examen civique dure au maximum 45 minutes sur tablette ou ordinateur.','https://formation-civique.interieur.gouv.fr/examen-civique/informations-g%C3%A9n%C3%A9rales-sur-lexamen-civique/']
]};
const questions=[
 ['En quelle année la Déclaration des droits de l’homme et du citoyen est-elle adoptée ?',['1789','1792','1848','1958'],0,'La Déclaration est adoptée en août 1789, pendant la Révolution française.',0],
 ['Quelle année marque la proclamation de la Première République ?',['1789','1792','1905','1958'],1,'La République est proclamée en septembre 1792, après l’abolition de la monarchie.',1],
 ['Que rappelle l’année 1848 ?',['La Constitution de la Ve République','Le suffrage universel masculin et l’abolition de l’esclavage','La loi de séparation','Le droit de vote des femmes'],1,'En 1848, la IIe République instaure le suffrage universel masculin et abolit l’esclavage dans les colonies françaises.',2],
 ['De quelle année date la loi de séparation des Églises et de l’État ?',['1848','1905','1944','1958'],1,'La loi du 9 décembre 1905 est un repère fondamental de la laïcité.',3],
 ['Quand les femmes ont-elles obtenu le droit de vote en France ?',['1789','1848','1905','1944'],3,'L’ordonnance du 21 avril 1944 leur reconnaît le droit de voter et d’être élues.',4],
 ['Quelle année correspond à la Constitution de la Ve République ?',['1792','1848','1944','1958'],3,'La Constitution de la Ve République date du 4 octobre 1958.',5],
 ['Quelle est la date de la fête nationale française ?',['1er mai','8 mai','14 juillet','11 novembre'],2,'Le 14 juillet évoque la prise de la Bastille et la Fête de la Fédération.',6],
 ['À partir de quel âge peut-on voter en France ?',['16 ans','18 ans','21 ans','25 ans'],1,'La majorité électorale est fixée à 18 ans pour les citoyens français remplissant les conditions requises.',7],
 ['Combien de chambres composent le Parlement français ?',['1','2','3','4'],1,'L’Assemblée nationale et le Sénat sont les deux chambres du Parlement.',8],
 ['Combien de députés siègent à l’Assemblée nationale ?',['348','500','577','650'],2,'L’Assemblée nationale compte 577 députés, élus dans autant de circonscriptions.',9],
 ['Quelle est la durée normale du mandat d’un député ?',['3 ans','4 ans','5 ans','6 ans'],2,'Le mandat dure normalement cinq ans, mais une dissolution peut y mettre fin plus tôt.',10],
 ['Combien de questions comporte l’examen civique officiel ?',['20','30','40','45'],2,'L’examen comporte 40 questions à choix multiples ; la durée maximale est de 45 minutes.',11]
];
const root=document.getElementById('dates-chiffres');if(!root)return;
const panels=[...root.querySelectorAll('.repere-panel')];
root.querySelectorAll('.repere-tabs button').forEach(button=>button.addEventListener('click',()=>{root.querySelectorAll('.repere-tabs button').forEach(tab=>tab.setAttribute('aria-selected',String(tab===button)));panels.forEach(panel=>panel.hidden=panel.id!==button.getAttribute('aria-controls'));}));
for(const [kind,items] of Object.entries(facts)){document.getElementById('repere-'+kind+'-grid').innerHTML=items.map(([number,title,detail,source])=>`<article class="repere-card"><strong>${number}</strong><h3>${title}</h3><p>${detail}</p><a href="${source}" target="_blank" rel="noopener noreferrer">Source officielle ↗</a></article>`).join('')}
let index=0,score=0,answered=false,finished=false;const position=document.getElementById('repere-position'),question=document.getElementById('repere-question'),choices=document.getElementById('repere-choices'),feedback=document.getElementById('repere-feedback'),next=document.getElementById('repere-next');
function render(){answered=false;const q=questions[index];position.textContent=`Question ${index+1} / ${questions.length} · ${score} bonne${score>1?'s':''} réponse${score>1?'s':''}`;question.textContent=q[0];choices.innerHTML='';q[1].forEach((choice,i)=>{const button=document.createElement('button');button.type='button';button.textContent=choice;button.addEventListener('click',()=>answer(i));choices.append(button)});feedback.hidden=true;next.hidden=true}
function answer(choice){if(answered)return;answered=true;const q=questions[index];if(choice===q[2])score++;[...choices.children].forEach((button,i)=>{button.disabled=true;if(i===q[2])button.classList.add('correct');else if(i===choice)button.classList.add('incorrect')});feedback.innerHTML='';const title=document.createElement('strong');title.textContent=choice===q[2]?'Bonne réponse !':'À retenir :';feedback.append(title,document.createElement('br'),document.createTextNode(q[3]+' '));const fact=[...facts.dates,...facts.chiffres][q[4]];const link=document.createElement('a');link.href=fact[3];link.target='_blank';link.rel='noopener noreferrer';link.textContent='Vérifier la source officielle ↗';feedback.append(link);feedback.hidden=false;next.hidden=false;next.textContent=index===questions.length-1?'Voir mon résultat':'Question suivante →'}
next.addEventListener('click',()=>{if(finished){index=0;score=0;finished=false;render()}else if(index<questions.length-1){index++;render()}else{finished=true;position.textContent=`Résultat : ${score} / ${questions.length}`;question.textContent='Entraînement terminé';choices.innerHTML='';feedback.hidden=false;feedback.textContent='Reprenez les cartes ci-dessus pour consolider les repères à revoir.';next.textContent='Recommencer'}});render();
})();
