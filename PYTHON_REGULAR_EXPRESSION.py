# REGULAR EXPREESSION
import re
data ='''Join Our Regular Expression workshop on 15/08/2025 from 9:00 to 12:00 ABCDE12345 www.google.com 7894561230,the time is 6:39 for queries ,contact 9876543210,email:
mailto:regextraining12@example.com.Learn pattern matching gtom www.inter.in , validation ,and text extraction 7543879214 effecitively in python,123456789012 javascript,and more,with hands
-on 14/aug/2025 examples and 7896543764 interactive practice +91 6789543210 www.qspiders.com.1234 5678 1234'''
'''a = re.findall('[6-9]{1}[0-9]{9}',data)
print(a)
'''
'''b = re.findall('[0-9]{2}[A-Z,a-z,0-9]{2,3}[0-9]{4}',data)
print(b)
'''

'''c = re.findall('www.[a-z 0-9]+.[a-z]{2,3}',data)
print(c)
'''

'''d = re.findall('[0-9]{4}\s[0-9]{4}\s[0-9]{4}',data)
print(d)'''

wikipedia = '''This week's article for improvement is graduation, the awarding of a diploma, academic degree, or other qualification.
You can improve this article by:

Finding reliable sources about the topic
Expanding and rewriting the "History" section
Adding more citations and replacing unreliable sources
You can be bold and start editing the article. Have questions or suggestions? Visit the article's talk page, or post at the Teahouse for general discussion.

For new editorsArchiveAbout
In the news
Raoni Metuktire in 2023
Raoni Metuktire
Indigenous Brazilian leader and environmentalist Raoni Metuktire (pictured) dies.
At least 64 people are killed in a 5.4 magnitude earthquake in Gansu province, China.
Explosions at an explosives manufacturing plant in Barič, Serbia, kill at least 14 people and injure more than 1,700 others.
The National Assembly of South Korea votes to impeach Chief Justice of the Supreme Court Cho Hee-dae for his conduct during the 2024 martial law crisis.
Ongoing: Iran warRusso-Ukrainian war timelineYemen offensives
Recent deaths: Bill GothardPasqual MaragallPaul MartinDon McLeanNigel HamptonSarah Chihaya
More current eventsNominate an article
On this day
December 18: National Day in Qatar (1878)

Epimetheus
Epimetheus
1622 – Portuguese forces and their Imbangala allies defeated the Kongo army at the Battle of Mbumbi.
1966 – Epimetheus (pictured), one of the moons of Saturn, was discovered, but was mistaken for Janus; it took twelve years to determine that they are two distinct objects sharing the same orbit.
1969 – On Her Majesty's Secret Service, the sixth James Bond film and the only one to star George Lazenby, premiered at the Odeon Luxe Leicester Square in London.
1979 – Mohammad Mofatteh, an Iranian philosopher, was assassinated by the Forqan Group.
1996 – The school board of Oakland, California, passed a controversial resolution officially declaring African-American Vernacular English to be a separate language or dialect.
Jean-Baptiste Lamarck (d. 1829)Lawrence Wong (b. 1972)Billie Eilish (b. 2001)Joseph Barbera (d. 2006)
More anniversaries: December 17December 18December 19
ArchiveBy emailList of days of the yearAbout
From today's featured list
Coat of arms of Botswana
Coat of arms of Botswana
General elections in Botswana are held every five years to elect representatives to the National Assembly of Botswana, the country's unicameral legislature. Botswana's electoral system relies on single-member constituencies and uses first-past-the-post voting. Botswana is a parliamentary republic with an executive presidency operating under a multi-party system. The country first adopted universal suffrage during the 1965 Bechuanaland general election. Following this election, Botswana gained full independence from the United Kingdom as the Republic of Botswana on 30 September 1966. The president of Botswana is chosen indirectly by the National Assembly, meaning that the presidential candidate that belongs to the political party which secures a governing majority of elected seats is automatically sworn in as president. The country has held 13 general elections since having self-governance. (Full list...)

Recently featured: CanidsUrmila Matondkar filmographyJimmy V Award
ArchiveMore featured lists
Today's featured picture
Ramnami Samaj	
The Ramnami Samaj is a Hindu sect founded by Sant Parasuram in the 1890s that worships the god Ram. Mainly based in Chhattisgarh, India, the sect is known for the practice of tattooing the name of Ram on their faces and bodies, and printing it on their clothes. This was initially a protest by Parasuram at being denied entry to a Hindu temple due to his low caste. This photograph, taken in 2022, shows a smiling member of the Ramnami Samaj with tattoos and wrapped in a shawl.

Photograph credit: Arpan Basu Chowdhury; edited by Roman Eisele

Recently featured: Axillary wrasseJane AustenAtlantic puffin
ArchiveMore featured pictures
Other areas of Wikipedia
Community portal – The central hub for editors, with resources, links, tasks, and announcements.
Village pump – Forum for discussions about Wikipedia itself, including policies and technical issues.
Site news – Sources of news about Wikipedia and the broader Wikimedia movement.
Teahouse – Ask basic questions about using or editing Wikipedia.
Help desk – Ask questions about using or editing Wikipedia.
Reference desk – Ask research questions about encyclopedic topics.
Content portals – A unique way to navigate the encyclopedia.
Wikipedia's sister projects
Wikipedia is written by volunteer editors and hosted by the Wikimedia Foundation, a non-profit organization that also hosts a range of other volunteer projects:

Wikimedia Commons logo Commons
Free media repository
MediaWiki logo MediaWiki
Wiki software development
 Meta-Wiki
Wikimedia project coordination
Wikibooks logo Wikibooks
Free textbooks and manuals
 Wikidata
Free knowledge base
Wikifunctions logo Wikifunctions
Catalog of computer functions
 Wikiquote
Collection of quotations
Wikisource logo Wikisource
Free-content library
Wikispecies logo Wikispecies
Directory of species
Wikiversity logo Wikiversity
Free learning tools
Wikivoyage logo Wikivoyage
Free travel guide
Wiktionary logo Wiktionary
Dictionary and thesaurus
Wikipedia languages
This Wikipedia is written in English. Many other Wikipedias are available; some of the largest are listed below.

1,000,000+ articles
العربيةDeutschEspañolفارسی‎FrançaisItalianoNederlands日本語PolskiPortuguêsРусскийSvenskaУкраїнськаTiếng Việt中文
250,000+ articles
Bahasa IndonesiaBahasa MelayuBân-lâm-gúБългарскиCatalàČeštinaDanskEestiΕλληνικάEsperantoEuskaraעבריתՀայերեն한국어MagyarNorsk bokmålRomânăSimple EnglishSlovenčinaSrpskiSrpskohrvatskiSuomiTürkçeOʻzbekcha
50,000+ articles
AsturianuAzərbaycancaবাংলাBosanskiکوردیFryskGaeilgeGalegoHrvatskiქართულიKurdîLatviešuLietuviųമലയാളംМакедонскиမြန်မာဘာသာNorsk nynorskਪੰਜਾਬੀShqipSlovenščinaไทยతెలుగుاردو'''

'''wk = re.findall('[A-Z]{4}[a-z]{4}[0-9]{2}',wikipedia)
print(wikipedia)
'''