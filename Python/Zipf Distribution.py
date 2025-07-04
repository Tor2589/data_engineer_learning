#Zipf Distribution

'''
📘 What is Zipf Distribution?
Zipf’s Law says:

The frequency of an item is inversely proportional to its rank in a frequency table.

In simple terms:

The most frequent item appears ~twice as much as the second most, three times more than the third, etc.

🔥 Real-world examples:
Example	Zipf-like behavior
🗣Word frequency in language	"the" is most common, then "of", then "and"...
🌐Website visits	Google > YouTube > Facebook...
📱App downloads	WhatsApp > Instagram > Telegram...
📚Book sales	A few bestsellers dominate sales
🧾Product reviews	A few products get most of the reviews

A few items dominate — most get little attention. That’s Zipf.'''

from numpy import random
import matplotlib.pyplot as  plt
import seaborn as sns

x = random.zipf(a=2, size=(2, 3))
print(x)
sns.displot(x)
plt.show()
