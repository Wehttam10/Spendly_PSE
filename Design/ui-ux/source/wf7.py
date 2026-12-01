src=open('wf.py').read().split('groups=')[0]
exec(src)
S['Forecast']=('Spending Forecast','FR19 · UC19',[('text','Day 10 of 30 · Budget Summary'),('row','Category','Spent | May reach'),('row','Food','320 | 960'),('row','Transport','60 | 180'),('row','Study','100 | 300'),('text','⚠ Food may exceed its RM 400 limit'),('text','Needs at least 3 days of data'),tabs])
S['GoalEst']=('Goal Estimate','FR20 · UC20',[('text','Laptop fund · RM 1,000 by 30 Jun'),('bar','Saved RM 300 (30%)',0.3),('text','Suggested saving: RM 117 / month'),('text','Average saved: RM 100 / month'),('text','Estimated finish: 12 Jul'),('text','Status: Behind target date'),('btn','Add Savings'),tabs])
fig,ax=plt.subplots(figsize=(6.4,4.2));ax.set_xlim(-1,2*(W+6)-3);ax.set_ylim(-8,Hh+2);ax.axis('off')
for i,k in enumerate(['Forecast','GoalEst']):
    t,l,it=S[k];phone(ax,i*(W+6),t,l,it)
plt.savefig('fig/wf7.png',dpi=200,bbox_inches='tight',facecolor='white')
