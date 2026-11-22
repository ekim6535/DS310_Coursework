from mrjob.job import MRJob
from mrjob.step import MRStep
import sys

class problem_4(MRJob):
    def steps(self):
            return [
                  	MRStep(mapper = self.mapper_1,
                           	reducer = self.reducer_1),
                                                   		
                    MRStep(mapper = self.mapper_2,
                           	       reducer = self.reducer_2)
            ]

    def mapper_1(self, _, line):
        # define your first map method here
        if line.strip() == "":
            return

        parts = line.split(';')
        main_data = parts[0]
        
        fields = main_data.split(',')
        
        if len(fields) >= 5:
            email = fields[4].strip()
            if '@' in email and email != '':
                domain = email.split('@')[1]
                yield (domain, 1)
        

    def reducer_1(self, key, counts):
        # define your first reduce method here
        yield (key, sum(counts))

    
    def mapper_2(self, domain, count):
        # define your second map method here
        yield (None, (count, domain))
        

    def reducer_2(self, key, count_domain_pairs):
        # define your second reduce method here
        max_count, max_domain = max(count_domain_pairs)
        yield max_domain, max_count
        
if __name__ == '__main__':
    problem_4.run()