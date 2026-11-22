#
# DS310 MongoDB Query Problems
#

#
# For each query, use a text editor to add the appropriate XQuery
# command between the triple quotes provided for that query's variable.
#
# For example, here is how you would include a query that finds
# the names of all movies in the database from 1990.
#
sample = """
    db.movies.find( { year: 1990 }, 
                    { name: 1, _id: 0 } )
"""

#
# 1. Put your query for this problem between the triple quotes found below.
#    Follow the same format as the model query shown above.
#
query1 = """
	db.people.find(
    		{
        			"name": {"$in": ["Michelle Yeoh", "Jamie Lee Curtis"]}
    		},
    		{
        			"_id": 0,
       			 "name": 1,
        			"dob": 1,
       			 "pob": 1
    		}
	)
"""

#
# 2. Put your query for this problem between the triple quotes found below.
#
query2 = """
db.movies.find(
    {
        "rating": {"$exists": false},
        "year": {"$gte": 1960}
    },
    {
        "_id": 0,
        "name": 1,
        "year": 1
    }
)

"""

#
# 3. Put your query for this problem between the triple quotes found below.
#
query3 = """
db.oscars.distinct(
    "movie.name",
    {
        "movie.name": {"$regex": "^The "}
    }
)
"""

#
# 4. Put your query for this problem between the triple quotes found below.
#
query4 = """
db.movies.find(
    {
        "rating": "G"
    },
    {
        "_id": 0,
        "name": 1,
        "year": 1
    }
).sort({"year": -1}).limit(1)
"""

#
# 5. Put your query for this problem between the triple quotes found below.
#
query5 = """
db.people.find(
    {
        "pob": {"$regex": "Mexico$"},
        "hasActed": true
    },
    {
        "_id": 0,
        "name": 1,
        "pob": 1
    }
)
"""

#
# 6. Put your query for this problem between the triple quotes found below.
#
query6 = """
db.movies.count(
    {
        "rating": "R",
        "runtime": {"$gte": 120, "$lte": 180}
    }
)
"""



#
# 7. Put your query for this problem between the triple quotes found below.
#
query7 = """
db.movies.aggregate([
    {
        "$match": {
            "runtime": {"$gte": 120, "$lte": 180}
        }
    },
    {
        "$group": {
            "_id": "$rating",
            "num_2_3_hours": {"$sum": 1},
            "shortest": {"$min": "$runtime"},
            "longest": {"$max": "$runtime"}
        }
    },
    {
        "$match": {
            "_id": {"$ne": null}
        }
    },
    {
        "$project": {
            "_id": 0,
            "rating": "$_id",
            "num_2_3_hours": 1,
            "shortest": 1,
            "longest": 1
        }
    },
    {
        "$sort": {"rating": 1}
    }
])

"""

#
# 8. Put your query for this problem between the triple quotes found below.
#
query8 = """
db.movies.aggregate([
    {
        "$match": {
            "directors.name": "Christopher Nolan"
        }
    },
    {
        "$group": {
            "_id": null,
            "num_movies": {"$sum": 1},
            "movies": {"$addToSet": "$name"},
            "avg_runtime": {"$avg": "$runtime"},
            "top_rank": {"$min": "$earnings_rank"}
        }
    },
    {
        "$project": {
            "_id": 0,
            "num_movies": 1,
            "movies": 1,
            "avg_runtime": 1,
            "top_rank": 1
        }
    }
])
"""

#
# 9. Put your query for this problem between the triple quotes found below.
#
query9 = """
db.movies.aggregate([
    {
        "$match": {
            "directors.name": "Christopher Nolan"
        }
    },
    {
        "$group": {
            "_id": null,
            "num_movies": {"$sum": 1},
            "movies": {"$addToSet": "$name"},
            "avg_runtime": {"$avg": "$runtime"},
            "top_rank": {"$min": "$earnings_rank"}
        }
    },
    {
        "$project": {
            "_id": 0,
            "num_movies": 1,
            "movies": 1,
            "avg_runtime": 1,
            "top_rank": 1
        }
    }
])
"""

#
# 10. Put your query for this problem between the triple quotes found below.
#
query10 = """
db.movies.aggregate([
    {
        "$match": {
            "earnings_rank": {"$exists": true}
        }
    },
    {
        "$unwind": "$directors"
    },
    {
        "$group": {
            "_id": "$directors.name",
            "num_top_grossers": {"$sum": 1}
        }
    },
    {
        "$project": {
            "_id": 0,
            "director": "$_id",
            "num_top_grossers": 1
        }
    },
    {
        "$sort": {"num_top_grossers": -1, "director": 1}
    },
    {
        "$limit": 4
    }
])
"""
