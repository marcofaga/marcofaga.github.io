import os
S='' # rodar na raiz do repositório: python scripts/gera_paginas.py
CSS='''/* Página inicial e portfólio (reforma de 12/2026) */
.mf p{line-height:1.65}
.mf-intro{font-size:1.02em}
.mf-contato{margin:1.2em 0 2.2em;display:flex;flex-wrap:wrap;gap:10px}
.mf-contato a{display:inline-block;padding:9px 18px;border:1px solid #1f3a55;border-radius:6px;color:#1f3a55;text-decoration:none;font-size:.85em}
.mf-contato a.principal{background:#1f3a55;color:#fff}
.mf-contato a:hover{opacity:.85}
.mf h2{margin:1.8em 0 .8em;padding-bottom:.3em;border-bottom:1px solid #ddd;font-size:1.2em}
.mf-grade{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:22px}
.mf-card{border:1px solid #ddd;border-radius:10px;overflow:hidden;display:flex;flex-direction:column;background:#fff;color:#333}
.mf-topo{height:150px;background:#f3f5f8;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border-bottom:1px solid #e6e6e6;overflow:hidden}
.mf-topo img{width:100%;height:100%;object-fit:contain;background:#fff;margin:0;border-radius:0}
.mf-topo img[src*="card-"]{object-fit:cover}
.mf-topo strong{font-size:2.1em;line-height:1.1;color:#1f3a55}
.mf-topo span{font-size:.75em;color:#555;padding:0 14px;margin-top:4px}
.mf-corpo{padding:14px 16px 16px;display:flex;flex-direction:column;flex:1}
.mf-corpo h3{margin:0 0 .3em;font-size:.95em;line-height:1.35}
.mf-meta{font-size:.7em;color:#666;margin:0 0 .6em !important}
.mf-corpo p{font-size:.8em;margin:0 0 .8em}
.mf-tags{margin-top:auto !important;margin-bottom:0 !important}
.mf-tags span{display:inline-block;background:#eef2f7;color:#1f3a55;border-radius:12px;padding:2px 10px;margin:0 5px 5px 0;font-size:.85em}
.mf-link{font-weight:bold}
'''
open(S+'assets/css/projetos.css','w',encoding='utf-8',newline='\n').write(CSS)
IMG=lambda f,alt:('img',f,alt)
NUM=lambda n,l:('num',n,l)
P={
'apagao':dict(u='https://maf-datascience.github.io/apagao-sp/',tags=['R','Quarto','ANEEL'],
 pt=('Apagão-SP','2026 – atual · projeto próprio',IMG('card-apagao.png','Gráfico da frequência mensal de interrupções de energia em São Paulo'),
  'Observatório da falta de energia na cidade de São Paulo, com edições mensais feitas a partir dos dados da ANEEL.',
  'Observatório público sobre as interrupções não programadas de energia na cidade de São Paulo, com edições mensais, mapas e séries interativas. O processamento em R usa os microdados da ANEEL desde 2018 e calcula a duração (DEC) e a frequência (FEC) das interrupções. Um monitor verifica todos os dias se há dados novos. O código é aberto.','Ver o observatório'),
 en=('Apagão-SP','2026 – present · own project',IMG('card-apagao.png','Chart of the monthly frequency of power outages in São Paulo'),
  'An observatory of power outages in the city of São Paulo, with monthly editions based on data from ANEEL, the Brazilian electricity regulator.',
  'A public observatory of unplanned power outages in the city of São Paulo, with monthly editions, maps and interactive series. The R pipeline uses microdata from ANEEL, the Brazilian electricity regulator, since 2018 and calculates the duration (DEC) and frequency (FEC) of outages. A monitor checks for new data every day. The code is open.','Visit the observatory (in Portuguese)')),
'embargo':dict(u='https://marcofaga.github.io/embargometro/',tags=['R','GIS','Quarto'],
 pt=('Embargômetro','2026 – atual · projeto próprio',IMG('card-embargometro.png','Mapa da Amazônia Legal com a área desmatada e a parte embargada em cada município'),
  'Observatório que mede quanto do desmatamento alertado na Amazônia Legal recebe embargo (a proibição de usar a área desmatada ilegalmente), em quanto tempo, e se a floresta voltou a crescer.',
  'Observatório público que mede quanto do desmatamento alertado na Amazônia Legal recebe embargo (a proibição de usar a área desmatada ilegalmente), em quanto tempo e em quais municípios, e se a floresta voltou a crescer. Cruza os alertas de desmatamento por satélite do Inpe (Deter) com os embargos do Ibama, do ICMBio e de órgãos estaduais e com o mapa oficial de uso da terra (TerraClass). Tem gráficos, mapa e consulta por município.','Ver o observatório'),
 en=('Embargômetro','2026 – present · own project',IMG('card-embargometro.png','Map of the Brazilian Legal Amazon with deforested and embargoed area by municipality'),
  'An observatory that measures how much of the deforestation detected in Brazil’s Legal Amazon is placed under embargo (a ban on using illegally deforested land), how long that takes, and whether the forest has grown back.',
  'A public observatory that measures how much of the deforestation detected in Brazil’s Legal Amazon is placed under embargo (a ban on using illegally deforested land), how long that takes and in which municipalities, and whether the forest has grown back. It overlays satellite deforestation alerts from Inpe (Deter) with embargoes from federal and state agencies and with the official land use map (TerraClass). It includes charts, a map and a search by municipality.','Visit the observatory (in Portuguese)')),
'covid':dict(u='https://observcovid.miami.edu/',tags=['Python','Web scraping','R'],
 pt=('Observatório da COVID-19 na América Latina','2020 – 2021 · University of Miami',NUM('27','estados brasileiros acompanhados'),
  'Em um consórcio internacional de pesquisadores, coletei e analisei as medidas dos 27 estados brasileiros contra a pandemia.',
  'Em um consórcio internacional de pesquisadores, fui responsável pelos dados do Brasil. Coletei e analisei as medidas dos 27 estados contra a pandemia e ajudei a desenvolver o painel interativo. Os dados deram origem a artigos na <em>BMJ Global Health</em> e na <em>Scientific Data</em>.','Ver o observatório'),
 en=('COVID-19 Observatory for Latin America','2020 – 2021 · University of Miami',NUM('27','Brazilian states tracked'),
  'In an international research consortium, I collected and analyzed the measures adopted by the 27 Brazilian states against the pandemic.',
  'In an international research consortium, I was responsible for the data on Brazil. I collected and analyzed the measures adopted by the 27 states against the pandemic and helped develop the interactive dashboard. The data led to articles in <em>BMJ Global Health</em> and <em>Scientific Data</em>.','Visit the observatory')),
'cade':dict(u=None,tags=['Python','OCR','LLM'],
 pt=('Dados históricos do CADE','2025 – 2026 · PNUD e CADE',NUM('760+','processos administrativos transformados em dados'),
  'Para apoiar auditorias de órgãos de controle, transformei processos antigos do CADE, o órgão de defesa da concorrência, em bancos de dados, com inteligência artificial e conferência humana.',
  'Para apoiar auditorias de órgãos de controle, transformei mais de 760 processos administrativos antigos do CADE, o órgão de defesa da concorrência, em bancos de dados. A extração usou reconhecimento de texto e modelos de linguagem, com conferência humana de todos os resultados. Também escrevi o manual de qualidade de dados e o apresentei em uma capacitação da equipe.',None),
 en=('Historical case data at CADE','2025 – 2026 · UNDP and CADE',NUM('760+','administrative cases turned into data'),
  'To support audits by oversight bodies, I turned old case files from CADE, the Brazilian antitrust authority, into databases, using artificial intelligence and human review.',
  'To support audits by oversight bodies, I turned more than 760 old administrative case files from CADE, the Brazilian antitrust authority, into databases. Extraction used text recognition and language models, with human review of all results. I also wrote the data quality manual and presented it in a staff training session.',None)),
'aprendiz':dict(u=None,tags=['R','Power BI','Monitoramento|Monitoring'],
 pt=('Territórios em Rede','2022 – 2024 · Cidade Escola Aprendiz e Fundação Vale',NUM('10 mil+','crianças acompanhadas em 16 municípios'),
  'Em um programa contra a evasão escolar, criei o sistema que acompanhava a frequência das crianças e os painéis usados pelas equipes.',
  'Liderei a área de dados de um programa contra a evasão escolar em 16 municípios. Criei o sistema que acompanhava a frequência de mais de 10 mil crianças, com formulários enviados às escolas, e os painéis usados pelas equipes técnicas e de gestão.',None),
 en=('Territórios em Rede','2022 – 2024 · Cidade Escola Aprendiz and Fundação Vale',NUM('10,000+','children tracked in 16 municipalities'),
  'In a program to reduce school dropout, I created the system that tracked children’s attendance and the dashboards used by the teams.',
  'I led the data area of a program to reduce school dropout in 16 municipalities. I created the system that tracked the attendance of more than 10,000 children, using forms sent to schools, and the dashboards used by the technical and management teams.',None)),
'dieese':dict(u=None,tags=['XLSForm','R','Dashboards'],
 pt=('Pesquisa com ambulantes de São Paulo','2025 · DIEESE e F&amp;F Consultoria',NUM('3 mil+','entrevistas de campo'),'',
  'Programei o questionário, com sorteio automático dos entrevistados, e os painéis que mostravam no mapa, em tempo real, o andamento de mais de 3 mil entrevistas com vendedores ambulantes. Também cuidei do tratamento e da entrega da base final.',None),
 en=('Survey of street vendors in São Paulo','2025 · DIEESE and F&amp;F Consultoria',NUM('3,000+','field interviews'),'',
  'I programmed the questionnaire, with automated random selection, and the dashboards that mapped the progress of more than 3,000 interviews with street vendors in real time. I also handled data processing and delivery of the final dataset.',None)),
'bens':dict(u='https://github.com/marcofaga/bert_bens_candidatos_tse',tags=['Python','R','BERT'],
 pt=('Bens de candidatos, 2006 a 2026','Desde 2024 · FGV, CEPESPData',NUM('5 milhões+','registros de bens classificados'),
  'Padronizei com redes neurais as declarações de bens de candidatos nas eleições brasileiras, hoje em uma base única.',
  'Classifiquei em seis categorias mais de 5 milhões de registros de bens de candidatos, escritos sem padrão, com um modelo de rede neural para o português (BERTimbau). Em uma amostra de 900 registros de 2006 a 2022, conferida à mão, o acerto foi de 99,3%.','Ver o código'),
 en=('Assets of political candidates, 2006–2026','Since 2024 · FGV, CEPESPData',NUM('5 million+','asset records classified'),
  'I used neural networks to standardize the assets declared by candidates in Brazilian elections, now in a single database.',
  'I classified more than 5 million records of candidates’ assets, written with no standard format, into six categories, using a neural network model for Portuguese (BERTimbau). In a sample of 900 records from 2006 to 2022, checked by hand, accuracy was 99.3%.','View the code')),
'mapas':dict(u='https://gv-cepesp.github.io/mapaseleitorais2023/',tags=['R','sf','GIS'],
 pt=('Mapas eleitorais com R','2023 · Coda.Br, FGV CEPESP',IMG('port03.png','Três mapas do Brasil com resultados eleitorais por município'),
  'Oficina sobre análise e mapas de dados eleitorais, com todo o material aberto.',
  'Oficina na Coda.Br 2023 sobre análise e mapas de dados eleitorais, inclusive dentro dos municípios. O material foi feito em parceria com Lucas Gelape e João Victor Guedes-Neto e está aberto.','Ver o material'),
 en=('Electoral maps with R','2023 · Coda.Br, FGV CEPESP',IMG('port03.png','Three maps of Brazil with election results by municipality'),
  'A workshop on analyzing and mapping electoral data, with all materials openly available.',
  'A workshop at Coda.Br 2023 on analyzing and mapping electoral data, including within municipalities. The materials were prepared with Lucas Gelape and João Victor Guedes-Neto and are openly available.','View the materials (in Portuguese)')),
'votomaps':dict(u='https://votomaps.com.br/',tags=['JavaScript','Mapbox','IBGE'],
 pt=('VotoMaps','2022 – 2024',NUM('40+','candidatos atendidos'),'',
  'Plataforma de mapas e relatórios eleitorais que criei e desenvolvi, usada por campanhas de mais de 40 candidatos a deputado e vereador em 2022 e 2024. Mostra a votação por local e cruza os votos com o perfil do eleitorado, a partir dos setores censitários do IBGE.','Ver o site'),
 en=('VotoMaps','2022 – 2024',NUM('40+','candidates served'),'',
  'A platform for electoral maps and reports that I created and developed, used by the campaigns of more than 40 candidates for state and federal deputy and city councilor in 2022 and 2024. It shows votes by polling place and combines them with voter profiles based on census tracts.','Visit the site (in Portuguese)')),
'seade':dict(u='https://github.com/marcofaga/scrap_eleicoes_seade',tags=['Python','Scrapy'],
 pt=('Eleições municipais paulistas, 1982 a 1996','Código aberto',IMG('port04.png','Ilustração do projeto de coleta de dados'),'',
  'Coleta automatizada dos resultados para prefeito e vereador publicados pela Fundação SEADE, organizados em arquivos com os códigos do IBGE e do TSE e dicionário de variáveis.','Ver o código'),
 en=('São Paulo municipal elections, 1982–1996','Open code',IMG('port04.png','Illustration of the data collection project'),'',
  'Automated collection of results for mayor and city council published by Fundação SEADE, organized into files with official municipality codes and a data dictionary.','View the code')),
'aula':dict(u='https://github.com/marcofaga/aula_dados_eleitorais_no_R',tags=['R'],
 pt=('Dados eleitorais com R','Aula',IMG('port02.png','Logotipo da linguagem R'),'',
  'Aula prática de introdução ao R com dados da eleição presidencial de 2014: importar, tratar, visualizar e cruzar os dados do TSE com indicadores socioeconômicos.','Ver o material'),
 en=('Electoral data with R','Class',IMG('port02.png','Logo of the R language'),'',
  'A hands-on introduction to R with data from the 2014 presidential election: importing, cleaning, visualizing and combining official electoral data with socioeconomic indicators.','View the materials (in Portuguese)')),
}
def card(k,l,longo):
    p=P[k]; t,meta,top,curto,lon,lk=p[l]; i=0 if l=='pt' else 1
    topo=f'<img src="/images/{top[1]}" alt="{top[2]}">' if top[0]=='img' else f'<strong>{top[1]}</strong><span>{top[2]}</span>'
    link=f'\n    <p><a class="mf-link" href="{p["u"]}">{lk}</a></p>' if p['u'] else ''
    tags=''.join(f'<span>{(x.split("|")*2)[i] if "|" in x else x}</span>' for x in p['tags']) if longo else ''
    return f'''<div class="mf-card">
  <div class="mf-topo">{topo}</div>
  <div class="mf-corpo">
    <h3>{t}</h3>
    <p class="mf-meta">{meta}</p>
    <p>{lon if longo else curto}</p>{link}'''+(f'\n    <p class="mf-tags">{tags}</p>' if tags else '')+'\n  </div>\n</div>\n'
grade=lambda ks,l,longo:'<div class="mf-grade">\n'+''.join(card(k,l,longo) for k in ks)+'</div>\n'
def grava(f,fm,corpo):
    open(S+f,'w',encoding='utf-8',newline='\n').write('---\n'+fm+'---\n\n<link rel="stylesheet" href="/assets/css/projetos.css">\n<div class="mf">\n'+corpo+'</div>\n')
HOME=['apagao','embargo','cade','aprendiz','covid','bens']
grava('_pages/about.html','permalink: /\ntitle: "Ciência de dados para pesquisa e políticas públicas"\nauthor_profile: true\nredirect_from:\n  - /about/\n  - /about.html\n',
'''<div class="mf-intro">
<p>Cientista de dados e pesquisador há 18 anos, sou doutor em Ciência Política pela Unicamp e faço pós-doutorado na FGV (CEPESP). Em 2020, fui pesquisador visitante no MIT.</p>
<p>Trabalho com dados de interesse público em áreas como eleições, educação, saúde, trabalho e meio ambiente. Reúno bases dispersas ou de acesso difícil, organizo e documento os dados e faço análises estatísticas, espaciais e de efeito de políticas públicas. Também lido com inteligência artificial para classificar textos e montar bases de dados a partir de dados não estruturados.</p>
</div>
<div class="mf-contato"><a class="principal" href="mailto:marcofaga@gmail.com">Conversar sobre um projeto</a><a href="/files/cv_atualizado_pt_marco_faganello.pdf">Ver o CV</a></div>
<h2>Alguns trabalhos</h2>
'''+grade(HOME,'pt',False)+'''<p style="margin-top:1.2em"><a href="/portfolio/">Ver todos no portfólio</a></p>
<h2>Pesquisa acadêmica</h2>
<p>Publiquei artigos em coautoria na <em>World Development</em>, sobre transferência de renda e trabalho infantil, e na <em>BMJ Global Health</em> e na <em>Scientific Data</em>, sobre as medidas de governos do Brasil e de outros países das Américas contra a COVID-19. Na <em>Revista de Sociologia e Política</em>, também em coautoria, analisei a geografia do voto na eleição de 1989. <a href="/publications/">Ver as publicações</a></p>
<h2>Consultoria</h2>
<p>Pela MAF dataScience, presto consultoria a organismos internacionais, organizações sociais, universidades e campanhas eleitorais. Trabalho principalmente com R e Python. Para conversar sobre um projeto, escreva para <a href="mailto:marcofaga@gmail.com">marcofaga@gmail.com</a>.</p>
''')
grava('en/index.html','permalink: /en/\ntitle: "Data science for research and public policy"\nauthor_profile: true\n',
'''<div class="mf-intro">
<p>I have been a data scientist and researcher for 18 years. I hold a PhD in Political Science from Unicamp and am a postdoctoral researcher at FGV (CEPESP), in Brazil. In 2020, I was a visiting scholar at MIT.</p>
<p>I work with public interest data in areas such as elections, education, health, labor and the environment. I bring together scattered or hard-to-access sources, organize and document the data, and carry out statistical, spatial and policy impact analyses. I also use artificial intelligence to classify texts and build databases from unstructured data.</p>
</div>
<div class="mf-contato"><a class="principal" href="mailto:marcofaga@gmail.com">Talk about a project</a><a href="/files/cv_atualizado_en_marco_faganello.pdf">View CV</a></div>
<h2>Selected work</h2>
'''+grade(HOME,'en',False)+'''<p style="margin-top:1.2em"><a href="/en/portfolio/">See the full portfolio</a></p>
<h2>Academic research</h2>
<p>I have co-authored articles in <em>World Development</em>, on cash transfers and child labor, and in <em>BMJ Global Health</em> and <em>Scientific Data</em>, on the measures taken by governments in Brazil and other countries in the Americas against COVID-19. In <em>Revista de Sociologia e Política</em>, also with co-authors, I analyzed the geography of the vote in Brazil’s 1989 presidential election. <a href="/en/publications/">See publications</a></p>
<h2>Consulting</h2>
<p>Through MAF dataScience, I provide consulting to international organizations, nonprofits, universities and electoral campaigns. I work mainly with R and Python. To talk about a project, write to <a href="mailto:marcofaga@gmail.com">marcofaga@gmail.com</a>.</p>
''')
SEC=[('Observatórios','Observatories',['apagao','embargo','covid']),('Políticas públicas','Public policy',['cade','aprendiz','dieese']),('Eleições','Elections',['bens','votomaps','seade']),('Aulas e oficinas','Classes and workshops',['mapas','aula'])]
for l,f,per,t in (('pt','_pages/portfolio.html','/portfolio/','Portfólio'),('en','en/portfolio/portfolio.html','/en/portfolio/','Portfolio')):
    grava(f,f'layout: archive\ntitle: "{t}"\npermalink: {per}\nauthor_profile: true\n',''.join(f'<h2>{a if l=="pt" else b}</h2>\n'+grade(k,l,True) for a,b,k in SEC))
