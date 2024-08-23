"""PySpark jobs for the high-volume clickstream / sessionisation path.

These run on Dataproc (see terraform/dataproc.tf). Spark is lazy-imported inside
the builders so the package imports fine on a driver box without pyspark.
"""
