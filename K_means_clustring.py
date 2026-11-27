###-------------------------------------Problem Statement----------------------------###
###'''A Mall wants to understand their costomer base batter to improve its marketing strategy,
###the goal is to clustring the costomer into group based on their their anual income And
###spending scores, so mareting team trailer their capaings to each cluster's preference and behaviors'''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans, k_means
## GEnrate data set
np.random.seed(42)
data={'annul_income':np.random.randint(30000,100000,100),'spending_score':np.random.randint(1,100,100)}
df=pd.DataFrame(data)
# print(df)
x= df.values
Kmeans= KMeans(n_clusters=3,random_state=42)
df['Cluster']= Kmeans.fit_predict(x)
# print(df)
plt.scatter(df['annul_income'],df['spending_score'],c=df['Cluster'],cmap='rainbow')
plt.title('KMeans Clustring annul income vs spending score')
plt.xlabel('annul income')
plt.ylabel('spending score')
plt.show()
user_input= {'annul_income':[float(input('Enter your annul income'))],'spending_score':[float(input('enter your spending score'))]}
user_df=pd.DataFrame(user_input)
usercluster=Kmeans.predict(user_df)
print(f'the user belongs to cluster:{usercluster[0]}')
