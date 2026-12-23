import json,pathlib
root=pathlib.Path('/home/hatch/workspace/commercial/mathnet')
facts=json.load(open(root/'cycle24-work/v43-bl-fix/ai-facts-pre-bl.json'))
by={r['id']:r for r in facts}
# URL mapping id,field,url,publisher,title,year,primary(optional)
U=[
('FACT-082','corroborating_source','https://www.computerhistory.org/babbage/engines/','Computer History Museum','The Engines | Babbage Engine',2026,None),
('FACT-085','corroborating_source','https://plato.stanford.edu/archives/win2013/entries/goedel-incompleteness/','Stanford Encyclopedia of Philosophy (Stanford University)',"Gödel's Incompleteness Theorems",2013,None),
('FACT-088','corroborating_source','https://mathshistory.st-andrews.ac.uk/Biographies/Shannon/','MacTutor History of Mathematics (University of St Andrews)','Claude E Shannon (1916-2001) - Biography',2003,None),
('FACT-091','corroborating_source','https://www.computerhistory.org/timeline/1963/','Computer History Museum','1963 | Timeline of Computer History',2026,None),
('FACT-085','source','https://doi.org/10.1007/BF01700692','Springer / Monatshefte für Mathematik und Physik','Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I',1931,True),
('FACT-092','source','https://www.computerhistory.org/siliconengine/moores-law-predicts-the-future-of-integrated-circuits/','Computer History Museum (The Silicon Engine)','1965: Moore\'s Law Predicts the Future of Integrated Circuits',2026,False),
('FACT-094','source','https://doi.org/10.1109/TIT.1967.1053964','IEEE Transactions on Information Theory','Nearest Neighbor Pattern Classification',1967,True),
('FACT-094','corroborating_source','https://isl.stanford.edu/~cover/cover-papers.html','Stanford University (ISL)','Publications of Thomas M. Cover',2026,None),
('FACT-096','source','https://www.sciencedirect.com/book/monograph/9780444001795/computer-based-medical-consultations-mycin','Elsevier (ScienceDirect)','Computer-Based Medical Consultations: MYCIN (Shortliffe)',1976,True),
('FACT-100','source','https://doi.org/10.1017/S0140525X00005756','Cambridge University Press, Behavioral and Brain Sciences','Minds, brains, and programs',1980,True),
('FACT-100','corroborating_source','https://plato.stanford.edu/archives/win2024/entries/chinese-room/','Stanford Encyclopedia of Philosophy','The Chinese Room Argument',2024,None),
('FACT-104','source','https://doi.org/10.1207/s15516709cog1402_1','Wiley / Cognitive Science','Finding Structure in Time',1990,True),
('FACT-105','source','https://doi.org/10.1007/BF00994018','Springer / Machine Learning','Support-Vector Networks',1995,True),
('FACT-107','source','https://doi.org/10.1016/S0169-7552(98)00110-X','Elsevier / Computer Networks and ISDN Systems','The anatomy of a large-scale hypertextual Web search engine',1998,True),
('FACT-108','source','https://doi.org/10.1023/A:1010933404324','Springer / Machine Learning','Random Forests',2001,True),
('FACT-116','source','https://arxiv.org/abs/1512.03385','arXiv','Deep Residual Learning for Image Recognition',2015,True),
('FACT-120','source','https://academic.oup.com/bioinformatics/article/35/22/4862/5497249','Oxford University Press / Bioinformatics','AlphaFold at CASP13 (AlQuraishi)',2019,False),
('FACT-124','source','https://openai.com/index/dall-e/','OpenAI','DALL-E: Creating images from text (CLIP companion: openai.com/index/clip/)',2021,True),
('FACT-128','source','https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/','Google DeepMind','AI achieves silver-medal standard solving International Mathematical Olympiad problems',2024,True),
('FACT-096','corroborating_source','https://archive.computerhistory.org/resources/access/text/2019/05/102738856-05-01-acc.pdf','Computer History Museum','Oral History of Peter Hart, part 2',2018,None),
('FACT-099','corroborating_source','https://pubmed.ncbi.nlm.nih.gov/7370364/','PubMed / National Library of Medicine','Neocognitron: a self organizing neural network model',1980,None),
('FACT-105','corroborating_source','https://impact.ref.ac.uk/casestudies/CaseStudy.aspx?Id=30245','UK Research Excellence Framework (Royal Holloway)','VC Learning Theory and Support Vector Machines',2014,None),
('FACT-108','corroborating_source','https://www.stat.berkeley.edu/~breiman/randomforest2001.pdf','UC Berkeley Statistics','Random Forests (Breiman)',2001,None),
('FACT-110','corroborating_source','https://stanfordmag.org/contents/drivers-not-wanted','Stanford Magazine (Stanford University)','Drivers Not Wanted',2006,None),
('FACT-101','corroborating_source','https://dl.acm.org/doi/fullHtml/10.1145/3634901','ACM / Communications of the ACM','Historical Reflections: How the AI Boom Went Bust',2024,None),
('FACT-107','corroborating_source','https://cs-people.bu.edu/evimaria/cs565/pagerank.pdf','Boston University (Computer Science)','The PageRank Citation Ranking: Bringing Order to the Web',1998,None),
('FACT-111','corroborating_source','https://doi.org/10.1162/neco.2006.18.7.1527','MIT Press / Neural Computation','A Fast Learning Algorithm for Deep Belief Nets',2006,None),
('FACT-115','corroborating_source','https://ia903105.us.archive.org/3/items/arxiv-1409.0473/1409.0473.pdf','Internet Archive (arXiv)','Neural Machine Translation by Jointly Learning to Align and Translate',2015,None),
('FACT-116','corroborating_source','https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html','Computer Vision Foundation (CVPR 2016)','Deep Residual Learning for Image Recognition',2016,None),
('FACT-118','corroborating_source','https://deepmind.google/research/wavenet/','Google DeepMind','WaveNet',2026,None),
('FACT-125','corroborating_source','https://thehackernews.com/2021/06/github-launches-copilot-ai-powered-code.html','The Hacker News','GitHub Launches Copilot - AI-Powered Code Completion Tool',2021,None),
('FACT-130','corroborating_source','https://www.nature.com/articles/s41586-025-09422-z','Nature','DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning',2025,None),
('FACT-114','corroborating_source','https://www.nature.com/articles/nature14236','Nature','Human-level control through deep reinforcement learning',2015,None),
('FACT-115','source','https://arxiv.org/abs/1409.0473','arXiv','Neural Machine Translation by Jointly Learning to Align and Translate',2014,True),
('FACT-118','source','https://arxiv.org/abs/1609.03499','arXiv','WaveNet: A Generative Model for Raw Audio',2016,True),
('FACT-122','source','https://arxiv.org/abs/2005.14165','arXiv','Language Models are Few-Shot Learners',2020,True),
]
for id_,field,url,pub,title,year,prim in U:
    s=by[id_][field]; s.update(url=url,publisher=pub,title=title,year=year)
    if prim is not None: s['primary']=prim
# safety records loaded from sibling json
safety=json.load(open(root/'cycle24-work/v43-bl-fix/safety4.json'))
# BL-4 correct slots per Gemini verdict: 089/096/112/126 (fixer draft wrongly used 097/102)
for rec,newid in zip(sorted(safety,key=lambda r:r['sort_date']),['FACT-089','FACT-096','FACT-112','FACT-126']):
    rec=dict(rec); rec['id']=newid; by[newid].clear(); by[newid].update(rec)
# BL-5 date_anchor cleanup named by Gemini
for i in ('FACT-113','FACT-117','FACT-120','FACT-123','FACT-124','FACT-125','FACT-127','FACT-128','FACT-129','FACT-130','FACT-131','FACT-080'):
    if i in by: by[i]['date_anchor_type']='event'
by['FACT-079']['date_anchor_type']='enacted'
by['FACT-088']['sort_date']='1948-07'  # first instalment Jul 1948
# safety corroborators: replace weak EA forum / montana blog with stronger distinct parties
by['FACT-096']['corroborating_source'].update(url='https://www.anthropic.com/research/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training',publisher='Anthropic',title='Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training',year=2024)
by['FACT-126']['corroborating_source'].update(url='https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/',publisher='METR',title='Measuring AI Ability to Complete Long Tasks',year=2025)
facts.sort(key=lambda r:(r['sort_date'],r['id']))
assert len(facts)==131 and len({r['id'] for r in facts})==131
assert all(facts[i]['sort_date']<=facts[i+1]['sort_date'] for i in range(130))
json.dump(facts,open(root/'model/ai-facts.json','w'),indent=1,ensure_ascii=False)
print('applied urls',len(U),'safety',len(safety),'span',facts[0]['sort_date'],facts[-1]['sort_date'])

# FACT-097 qa staging + FACT-007 archIves typo (BL-5 / sweep)
by['FACT-097']['source'].update(url='https://www.nypl.org/research/research-catalog/bib/pb999568613506421',publisher='New York Public Library Research Catalog',title='The roots of backpropagation (Werbos, Wiley 1994, reprinting 1974 Harvard thesis)',year=1994)
by['FACT-007']['source']['url']='https://plato.stanford.edu/archives/sum2006/entries/computing-history/'
facts.sort(key=lambda r:(r['sort_date'],r['id']))
json.dump(facts,open(root/'model/ai-facts.json','w'),indent=1,ensure_ascii=False)
print('extra url fixes done')
