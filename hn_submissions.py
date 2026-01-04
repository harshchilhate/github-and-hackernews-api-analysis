from operator import itemgetter
import plotly.express as px
import requests

#Make an API call and check the reposne.
url = "https://hacker-news.firebaseio.com/v0/topstories.json"
r = requests.get(url)
print(f"Status code : {r.status_code}")

#process the information about each submission 
submission_ids = r.json()
submission_dicts = []
for submission_id in submission_ids[:25]:
    #Make an API call and check the response
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"


    r = requests.get(url)
    print(f"id : {submission_id}\tstatus{r.status_code}")
    response_dict = r.json()

    #Build a dictionary for each article.
    submission_dict = {
        'title':response_dict['title'],
        'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
        'comments': response_dict['descendants'],
    }
    submission_dicts.append(submission_dict)

submission_dicts = sorted(submission_dicts, key=itemgetter('comments'), reverse= True)
discussion, article_name = [], []

for submission_dict in submission_dicts:
    discussion.append(submission_dict['comments'])
    article_name.append(submission_dict['title'])

# Make visualization.

title = "Most Disscussed Article on Hacker-News"
lables = { 'x' : 'Article Name ', 'y' : 'Comment count'}
fig = px.bar(
    x=article_name,
    y=discussion,
    title=title,
    labels=lables,
    )

fig.update_layout(title_font_size = 28, xaxis_title_font_size= 20, yaxis_title_font_size= 20)
fig.show()