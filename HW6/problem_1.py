from mrjob.job import MRJob
import sys

class problem_3(MRJob):

    def mapper(self, _, line):
        # define your map method here
        if line.strip() == "" or line.startswith("id"):
            return
        # Split by semicolon first to separate main data from friends list
        parts = line.split(';')
        main_data = parts[0]  # Everything before the semicolon (or entire line if no friends list)
        
        # Now split the main data by commas
        fields = main_data.split(',')
        if len(fields) < 5:
            return  # skip malformed lines
        
        # Extract email field 
        email = fields[4].strip()
        
        # Get the domain part after '@'
        if '@' in email and email != '':
            domain = email.split('@')[1]
            yield (domain, 1)
    
    def reducer(self, key, counts):
        # define your reduce method here.
        yield (key, sum(counts))
        
if __name__ == '__main__':
    problem_3.run()