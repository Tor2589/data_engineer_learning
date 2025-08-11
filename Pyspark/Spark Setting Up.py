#pyspark setting up
#.appName("myspark") \     # Name of your Spark job
#.master("local[*]") \           # Run using all cores on local machine
#"local"	        Run locally using 1 core
#"local[2]"	Run locally using 2 cores
#"local[*]"	Run locally using all CPU cores
#"yarn"	        Run on Hadoop YARN cluster
#"spark://..."	Connect to a real Spark cluster]
#.getOrCreate()                  # Start session or reuse if exists

from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("MySpark").master("local[*]").getOrCreate()
print("spark set up successfully")

df = spark.read.format('csv').option('header',True).option('inferSchema',True).load('Sales.csv')
df.show()
