from mrjob.job import MRJob
import sys

class problem_5(MRJob):

    def mapper(self, _, line):
        # define your map method here. 
        if line.strip() == "":
            return
            
        fields = line.strip().split(',')
        
        if len(fields) >= 1:
            user_id = fields[0]
            
            # Check for friends list
            if ';' in line:
                friends_part = line.split(';')[1]
                friends = friends_part.split(',')
                num_friends = len(friends)
                yield (None, (num_friends, user_id))
            else:
                yield (None, (0, user_id))

    def reducer(self, key, counts):
        # define your reduce method here.
        max_count, max_user = max(counts)
        yield max_user, max_count

if __name__ == '__main__':
    problem_5.run()