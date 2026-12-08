SECTORS=[
 dict(key='consulting',host='consulting.calaverite.sa',ac='#1B3A5C',ac2='#12283F',acs='#EEF2F7',sub='CONSULTING',
  k=('Strategy · Governance · M&A','الاستراتيجية · الحوكمة · الاندماج والاستحواذ'),
  name=('Management Consulting','الاستشارات الإدارية'),
  desc=('Management consulting measured by results: Diagnostic & Assessment, Advisory Membership and AI-Driven Operational Transformation.','استشارات إدارية تُقاس بالنتائج: التشخيص والتقييم، والعضوية الاستشارية، والتحوّل التشغيلي بالذكاء الاصطناعي.'),
  mail='consulting@calaverite.sa'),
 dict(key='retail',host='retail.calaverite.sa',img='retail.jpg',ac='#8A6A3D',ac2='#6E5430',acs='#F6F1EA',sub='RETAIL',
  k=('Supply · Distribution · Brands · Digital','التوريد · التوزيع · العلامات التجارية · التجارة الرقمية'),
  name=('Retail & Commerce','التجزئة والتجارة'),
  desc=('Brand development, store operations, digital commerce, and supply and distribution.','تطوير العلامات التجارية، وتشغيل المتاجر، والتجارة الرقمية، والتوريد والتوزيع.'),
  mail='retail@calaverite.sa'),
 dict(key='realestate',host='realestate.calaverite.sa',ac='#2F5D50',ac2='#234638',acs='#EDF3F0',sub='REAL ESTATE',
  k=('Development · Investment','التطوير · الاستثمار'),
  name=('Real Estate','العقارات'),
  desc=('We develop and invest in real estate projects for the Group, and work with licensed brokers and real estate marketers to market them.','نطوّر ونستثمر في مشاريع عقارية لصالح المجموعة، ونعمل مع وسطاء ومسوّقين عقاريين مرخّصين لتسويقها.'),
  mail='info@calaverite.sa'),
 dict(key='construction',host='construction.calaverite.sa',ac='#9C4A26',ac2='#7C3A1D',acs='#F8EEE8',sub='CONSTRUCTION',
  k=('Project management · Delivery · Safety','إدارة المشاريع · التنفيذ · السلامة'),
  name=('Construction','الإنشاءات'),
  desc=('Management of infrastructure and urban and residential development projects, delivery partnerships with classified contractors, supply chains, and quality and safety.','إدارة مشاريع البنية التحتية والتطوير العمراني والسكني، وشراكات التنفيذ مع مقاولين مصنفين، وسلاسل الإمداد، والجودة والسلامة.'),
  mail='contracting@calaverite.sa'),
 dict(key='events',host='events.calaverite.sa',ac='#4A3A8C',ac2='#382B6C',acs='#F0EEF8',sub='EVENTS',
  k=('Production · Programming · Activations','الإنتاج · البرامج · التفعيلات'),
  name=('Events & Experiences','الفعاليات والتجارب'),
  desc=('Curated event production, cultural programming, and immersive experiences — from corporate forums and national celebrations to private gatherings and branded activations across the Kingdom.','إنتاج فعاليات منتقاة، وبرامج ثقافية، وتجارب غامرة؛ من المنتديات المؤسسية والاحتفالات الوطنية إلى المناسبات الخاصة وتفعيلات العلامات التجارية في أنحاء المملكة.'),
  mail='info@calaverite.sa'),
 dict(key='culture',host='culture.calaverite.sa',ac='#7A2335',ac2='#5E1A29',acs='#F7ECEE',sub='CULTURE',
  k=('Arts · Media · Entertainment','الفنون · الإعلام · الترفيه'),
  name=('Culture & Creative Industries','الثقافة والصناعات الإبداعية'),
  desc=('Investment and development across arts, media, entertainment and creative industries — supporting Saudi Vision 2030 cultural ambitions through content, talent and institutional partnerships.','الاستثمار والتطوير في الفنون والإعلام والترفيه والصناعات الإبداعية، دعمًا لطموحات رؤية السعودية 2030 الثقافية من خلال المحتوى والمواهب والشراكات المؤسسية.'),
  mail='info@calaverite.sa'),
]
for s in SECTORS: s['url']='https://'+s['host']+'/'
# الخيار (أ) المعتمد (committee-20261208-sites-9plus): القطاعات الأربعة الناشئة صفحات داخل القابضة calaverite.sa/sectors/<slug>
# مع تحويل 301 من نطاقاتها الفرعية. الاستشارات والتجزئة تبقيان موقعين مستقلين.
SLUGS={'realestate':'real-estate','construction':'construction','events':'events','culture':'culture'}
for s in SECTORS:
    if s['key'] in SLUGS: s['slug']=SLUGS[s['key']]
