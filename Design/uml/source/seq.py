from common import *
def seq(fname,parts,items,title=None,w=8):
    n=len(parts);xs=[ (i+0.5)*w/n for i in range(n)]
    X=dict(zip(parts,xs))
    # layout y
    y=0;pos=[]
    for it in items:
        k=it[0]
        h={'msg':1,'ret':1,'self':1.1,'fs':0.9,'else':0.8,'fe':0.4,'note':1}[k]
        y+=h;pos.append(y)
    H=y+3
    fig,ax=plt.subplots(figsize=(w,0.5*H+1.0));ax.set_xlim(0,w);ax.set_ylim(-H,2);ax.axis('off')
    for p in parts:
        ax.add_patch(Rectangle((X[p]-w/n*0.42,0.2),w/n*0.84,0.9,fc='#eef6ff' if p!='Student' else '#fff3d6',ec='black'))
        ax.text(X[p],0.65,p,ha='center',va='center',fontsize=7,weight='bold')
        ax.plot([X[p],X[p]],[0.2,-H+1],color='gray',ls='--',lw=0.8,zorder=0)
    stack=[]
    for it,y in zip(items,pos):
        k=it[0];Y=-y
        if k in('msg','ret'):
            a,b,l=it[1],it[2],it[3]
            ax.annotate('',xy=(X[b],Y),xytext=(X[a],Y),arrowprops=dict(arrowstyle='->' ,lw=1,ls='--' if k=='ret' else '-'))
            ax.text((X[a]+X[b])/2,Y+0.12,l,ha='center',va='bottom',fontsize=6.5)
        elif k=='self':
            p,l=it[1],it[2]
            ax.plot([X[p],X[p]+0.45,X[p]+0.45],[Y+0.1,Y+0.1,Y-0.3],'k',lw=1);ax.annotate('',xy=(X[p],Y-0.3),xytext=(X[p]+0.45,Y-0.3),arrowprops=dict(arrowstyle='->',lw=1))
            ax.text(X[p]+0.55,Y-0.1,l,ha='left',va='center',fontsize=6.5)
        elif k=='fs':
            stack.append((it[1],it[2],Y))
        elif k=='else':
            t,c,y0=stack[-1];ax.plot([0.3,w-0.3],[Y+0.3,Y+0.3],'k',ls=':',lw=1);ax.text(0.45,Y+0.15,'['+it[1]+']',fontsize=6.5,va='top',style='italic')
        elif k=='fe':
            t,c,y0=stack.pop()
            ax.add_patch(Rectangle((0.3,Y+0.2),w-0.6,y0-Y-0.2+0.3,fill=False,ec='black',lw=1,zorder=3))
            ax.add_patch(Rectangle((0.3,y0+0.3-0.45),0.7,0.45,fc='#ddd',ec='black',zorder=3))
            ax.text(0.65,y0+0.3-0.22,t,fontsize=6.5,weight='bold',ha='center',va='center',zorder=4)
            ax.text(1.1,y0+0.3-0.22,'['+c+']',fontsize=6.5,va='center',style='italic',zorder=4)
        elif k=='note':
            ax.text(w/2,Y,it[1],ha='center',fontsize=8,style='italic')
    plt.savefig(f'fig/{fname}.png',dpi=150,bbox_inches='tight',facecolor='white');plt.close()

S='Student';
# 1 add expense
seq('seq_add',[S,'ExpenseScreen','ExpenseController','Expense','BudgetAllocation'],[
 ('msg',S,'ExpenseScreen','enter details, tap Save'),
 ('msg','ExpenseScreen','ExpenseController','addExpense(data)'),
 ('self','ExpenseController','validate(data)'),
 ('fs','alt','input invalid'),
 ('ret','ExpenseController','ExpenseScreen','validationError'),
 ('ret','ExpenseScreen',S,'show error, nothing saved'),
 ('else','input valid'),
 ('msg','ExpenseController','Expense','save(data)'),
 ('ret','Expense','ExpenseController','saved'),
 ('msg','ExpenseController','BudgetAllocation','addSpent(amount)'),
 ('ret','BudgetAllocation','ExpenseController','usagePercent'),
 ('fs','opt','usagePercent >= 80%'),
 ('ret','ExpenseController','ExpenseScreen','alert(WARNING or OVER_BUDGET)'),
 ('ret','ExpenseScreen',S,'show warning / over-budget message'),
 ('fe',),('fe',),
 ('ret','ExpenseScreen',S,'show confirmation'),
])
# 2 delete expense
seq('seq_delete',[S,'ExpenseScreen','ExpenseController','Expense','BudgetAllocation'],[
 ('msg',S,'ExpenseScreen','select expense, tap Delete'),
 ('ret','ExpenseScreen',S,'ask for confirmation'),
 ('fs','alt','student confirms'),
 ('msg',S,'ExpenseScreen','confirm'),
 ('msg','ExpenseScreen','ExpenseController','deleteExpense(id)'),
 ('msg','ExpenseController','Expense','delete(id)'),
 ('msg','ExpenseController','BudgetAllocation','subtractSpent(amount)'),
 ('ret','ExpenseScreen',S,'show updated list and balance'),
 ('else','student cancels'),
 ('msg',S,'ExpenseScreen','cancel'),
 ('ret','ExpenseScreen',S,'keep expense unchanged'),
 ('fe',),
],w=8)
# 3 view budget summary
seq('seq_summary',[S,'BudgetScreen','BudgetController','MonthlyBudget','BudgetAllocation'],[
 ('msg',S,'BudgetScreen','open Budget Summary'),
 ('msg','BudgetScreen','BudgetController','getSummary(month)'),
 ('msg','BudgetController','MonthlyBudget','findByMonth(month)'),
 ('fs','alt','budget exists'),
 ('msg','BudgetController','BudgetAllocation','getAllocations(budget)'),
 ('ret','BudgetAllocation','BudgetController','allocated, spent, remaining per category'),
 ('ret','BudgetScreen',S,'show per-category and total figures'),
 ('else','no budget for month'),
 ('ret','BudgetScreen',S,'show message and link to Set Monthly Budget'),
 ('fe',),
])
# 4 set and allocate budget
seq('seq_allocate',[S,'BudgetScreen','BudgetController','MonthlyBudget','BudgetAllocation'],[
 ('msg',S,'BudgetScreen','enter total budget, tap Next'),
 ('msg','BudgetScreen','BudgetController','setMonthlyBudget(month, amount)'),
 ('fs','alt','amount invalid (empty, 0, negative, non-numeric)'),
 ('ret','BudgetScreen',S,'show error, ask for valid amount'),
 ('else','amount valid'),
 ('msg','BudgetController','MonthlyBudget','save(month, amount)'),
 ('ret','BudgetScreen',S,'open Allocate Budget'),
 ('msg',S,'BudgetScreen','enter amount per category, tap Save'),
 ('msg','BudgetScreen','BudgetController','allocate(allocations)'),
 ('fs','alt','sum of allocations > total budget'),
 ('ret','BudgetScreen',S,'show error, keep previous values'),
 ('else','sum <= total budget'),
 ('msg','BudgetController','BudgetAllocation','save(allocations)'),
 ('ret','BudgetScreen',S,'open Budget Summary'),
 ('fe',),('fe',),
])
# 5 update savings
seq('seq_savings',[S,'GoalScreen','GoalController','SavingGoal'],[
 ('msg',S,'GoalScreen','select goal, enter saving amount'),
 ('msg','GoalScreen','GoalController','addSaving(goalId, amount)'),
 ('fs','alt','amount invalid'),
 ('ret','GoalScreen',S,'show error message'),
 ('else','amount valid'),
 ('msg','GoalController','SavingGoal','addSaving(amount)'),
 ('ret','SavingGoal','GoalController','savedAmount, progressPercent'),
 ('fs','opt','savedAmount >= targetAmount'),
 ('msg','GoalController','SavingGoal','setStatus(ACHIEVED)'),
 ('fe',),
 ('ret','GoalScreen',S,'show updated progress (and congratulation if achieved)'),
 ('fe',),
],w=7)
