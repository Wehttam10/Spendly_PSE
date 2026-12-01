from common import *
fig,ax=plt.subplots(figsize=(11,7.2));ax.set_xlim(0,110);ax.set_ylim(0,72);ax.axis('off')
layers=[(52,'Presentation layer – mobile screens','Technology: Figma prototype (target: mobile app UI)','#eef6ff',
 ['Login /\nRegister','Home\nDashboard','Budget\nscreens','Expense\nscreens','Goal\nscreens']),
 (28,'Application logic layer – one module per feature','Technology: app code organised in five modules (planned)','#e9f7ec',
 ['Account\nregister, login,\nlogout','Budget\nbudget, allocation,\nalert, forecast','Expense\nadd, edit, delete,\nhistory','Goal\ncreate, edit, delete,\nsavings, estimate','Dashboard\nsummary of the\nother modules']),
 (4,'Data storage layer','Technology: local database, passwords stored as hashes (planned)','#fff3d6',
 ['Users','Budgets and\nallocations','Categories and\nexpenses','Saving\ngoals','(read by\nDashboard)'])]
xs=[6+i*20 for i in range(5)]
for y,t,tech,c,items in layers:
    ax.add_patch(FancyBboxPatch((1,y),108,20,boxstyle='round,pad=0.2',fc=c,ec='black'))
    ax.text(3,y+18,t,fontsize=10.5,weight='bold',va='center',zorder=5,bbox=dict(fc=c,ec='none',pad=1.5))
    ax.text(107,y+18,tech,fontsize=8,va='center',ha='right',style='italic',zorder=5,bbox=dict(fc=c,ec='none',pad=1.5))
    for x,it in zip(xs,items):
        ax.add_patch(FancyBboxPatch((x-0.5,y+2),17.5,11.5,boxstyle='round,pad=0.3',fc='white',ec='black'))
        ax.text(x+8.25,y+7.75,it,ha='center',va='center',fontsize=8)
for x in xs:
    for y0,y1 in [(52+2,28+13.8),(28+2,4+13.8)]:
        ax.annotate('',xy=(x+8.25,y1+0.5),xytext=(x+8.25,y0),arrowprops=dict(arrowstyle='<->',lw=1))
plt.savefig('fig/architecture.png',dpi=150,bbox_inches='tight',facecolor='white')
