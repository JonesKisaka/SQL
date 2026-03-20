from google.cloud import bigquery

# Create a client object
client = bigquery.Client()

#Construct a reference to the "Hacker News" dataset

dataset_ref = client.dataset("hacker_news", project="bigquery-public-data")

#API request to fetch the dataset 
dataset = client.get_dataset(dataset_ref)

#A dataset is just a collection of tables.

#List all the tables in the "Hacker News" dataset
tables = list(client.list_tables(dataset))

#Print names of all tables in the dataset
for table in tables:
    print(table.table_id)
