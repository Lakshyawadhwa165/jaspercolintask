import redis

r = redis.Redis(
    host='redis-19735.c10.us-east-1-3.ec2.redns.redis-cloud.com',
    port=19735,
    decode_responses=True,
    username="Lakshya Wadhwa",
    password="Lakshya@2001",
)

success = r.set('foo', 'bar')


result = r.get('foo')
print(result)