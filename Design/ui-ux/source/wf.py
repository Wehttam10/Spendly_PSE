from common import *
W,Hh=40,78
def phone(ax,x0,title,label,items):
    ax.add_patch(FancyBboxPatch((x0,0),W,Hh,boxstyle='round,pad=0.4,rounding_size=3',fc='white',ec='black',lw=1.5))
    ax.add_patch(Rectangle((x0,Hh-8),W,8,fc='#d9d9d9',ec='black'))
    ax.text(x0+W/2,Hh-4,title,ha='center',va='center',fontsize=9,weight='bold')
    y=Hh-12
    for it in items:
        k=it[0]
        if k=='field':
            ax.text(x0+3,y,it[1],fontsize=5.5,va='bottom');ax.add_patch(Rectangle((x0+3,y-6),W-6,5,fc='white',ec='gray'));y-=9.5
        elif k=='btn':
            ax.add_patch(FancyBboxPatch((x0+4,y-6),W-8,5.5,boxstyle='round,pad=0.2',fc='#bcd7f5',ec='black'));ax.text(x0+W/2,y-3.2,it[1],ha='center',va='center',fontsize=7.5,weight='bold');y-=9
        elif k=='text':
            ax.text(x0+3,y-2,it[1],fontsize=7,va='center');y-=5
        elif k=='row':
            ax.add_patch(Rectangle((x0+3,y-6),W-6,6,fc='#f4f4f4',ec='gray'));ax.text(x0+4.5,y-3,it[1],fontsize=6.5,va='center');
            if len(it)>2: ax.text(x0+W-4.5,y-3,it[2],fontsize=6.5,va='center',ha='right')
            y-=7.2
        elif k=='bar':
            ax.text(x0+3,y-1,it[1],fontsize=6.5,va='center');ax.add_patch(Rectangle((x0+3,y-6),W-6,2.6,fc='white',ec='black'));ax.add_patch(Rectangle((x0+3,y-6),(W-6)*it[2],2.6,fc='#7fb0e8',ec='black'));y-=9
        elif k=='tabs':
            ax.add_patch(Rectangle((x0,0),W,7,fc='#d9d9d9',ec='black'));
            for i,t in enumerate(it[1]): ax.text(x0+W*(i+0.5)/len(it[1]),3.5,t,ha='center',va='center',fontsize=5.8)
        elif k=='gap': y-=it[1]
    ax.text(x0+W/2,-4,label,ha='center',fontsize=7.5,style='italic')
tabs=('tabs',['Home','Budget','Expense','Goals'])
S={
'Login':('Login','FR02 · UC02',[('text','Spendly'),('gap',3),('field','Email'),('field','Password'),('btn','Log In'),('text','No account? Register')]),
'Register':('Register','FR01 · UC01',[('field','Name'),('field','Email'),('field','Password'),('btn','Register'),('text','Back to Log In')]),
'Home':('Home Dashboard','FR18 · UC18 (FR19)',[('text','Budget this month'),('bar','Spent / total',0.6),('text','Recent expenses'),('row','Lunch','RM 12'),('row','Bus','RM 3'),('text','Goal progress'),('bar','Laptop fund',0.3),('btn','+ Add Expense'),tabs]),
'SetBudget':('Set Monthly Budget','FR03 · UC04',[('text','Month: [ Dec 2026 ▾ ]'),('field','Total budget (RM)'),('btn','Next'),('text','Error message area'),tabs]),
'Allocate':('Allocate Budget','FR04–FR06 · UC05, UC06',[('text','Unallocated: RM 200'),('row','Food','[ 400 ]'),('row','Transport','[ 150 ]'),('row','Study','[ 250 ]'),('btn','+ Add category'),('btn','Save'),tabs]),
'Summary':('Budget Summary','FR07, FR19 · UC07, UC19',[('row','Category','Alloc | Spent | Left'),('row','Food','400 | 320 | 80'),('row','Transport','150 | 60 | 90'),('text','⚠ Food at 80% of allocation'),('text','Forecast: Food may reach RM 480'),tabs]),
'AddExp':('Add Expense','FR09 · UC08 (FR08, UC12)',[('field','Amount (RM)'),('field','Category ▾'),('field','Date'),('field','Note (optional)'),('btn','Save'),('text','Alert banner (≥ 80%)'),tabs]),
'History':('Expense History','FR12, FR13 · UC09–UC11',[('text','Filter: [Category ▾] [Date range]'),('row','12 Dec  Lunch','RM 12'),('row','12 Dec  Bus','RM 3'),('row','11 Dec  Books','RM 45'),('text','Day total / Month total'),('btn','Edit / Delete selected'),tabs]),
'Goals':('Goals List','FR16 · UC15',[('bar','Laptop fund  30%',0.3),('bar','Trip  75%',0.75),('bar','Emergency  10%',0.1),('btn','+ Add Goal'),tabs]),
'CreateGoal':('Create Goal','FR14 · UC13',[('field','Goal name'),('field','Target amount (RM)'),('field','Target date'),('btn','Save'),('text','Error message area'),tabs]),
'GoalDetail':('Goal Detail','FR15–FR17, FR20 · UC14, UC16, UC17, UC20',[('text','Laptop fund'),('bar','RM 300 of RM 1,000',0.3),('text','Remaining: RM 700'),('text','Suggested saving: RM 117 / month'),('text','Estimate: on track / behind'),('btn','Add Savings'),('btn','Edit  |  Delete'),tabs]),
'Cat':('Manage Categories','FR04 · UC06',[('row','Food','Edit | Del'),('row','Transport','Edit | Del'),('row','Study','Edit | Del'),('btn','+ Add category'),tabs]),
}
groups=[('wf1',['Login','Register']),('wf2',['Home','SetBudget']),('wf3',['Allocate','Cat']),('wf4',['Summary','AddExp']),('wf5',['History','Goals']),('wf6',['CreateGoal','GoalDetail'])]
for name,keys in groups:
    fig,ax=plt.subplots(figsize=(6.4,4.2));ax.set_xlim(-1,2*(W+6)-3);ax.set_ylim(-8,Hh+2);ax.axis('off')
    for i,k in enumerate(keys):
        t,l,it=S[k];phone(ax,i*(W+6),t,l,it)
    plt.savefig(f'fig/{name}.png',dpi=200,bbox_inches='tight',facecolor='white');plt.close()

# gantt
fig,ax=plt.subplots(figsize=(10,3.6))
tasks=[('Sprint 1 – Planning & Requirements',1,2,'#9ecae1'),('Sprint 2 – Design (UML, wireframes)',3,4,'#a1d99b'),('Sprint 3 – Prototype (Figma)',5,6,'#fdd0a2'),('Sprint 4 – Testing, fixes, final report',7,8,'#bcbddc')]
for i,(n,a,b,c) in enumerate(tasks):
    ax.barh(i,b-a+1,left=a-1,color=c,ec='black');ax.text(a-1+0.1,i,'  Week %d–%d'%(a,b),va='center',fontsize=8)
ax.set_yticks(range(len(tasks)));ax.set_yticklabels([t[0] for t in tasks],fontsize=8.5);ax.invert_yaxis()
ax.set_xticks([i+0.5 for i in range(8)]);ax.set_xticklabels(['W%d'%(i+1) for i in range(8)]);ax.set_xlim(0,8)
ax.grid(axis='x',ls=':');ax.set_xlabel('Project week')
plt.tight_layout();plt.savefig('fig/gantt.png',dpi=150,facecolor='white')
