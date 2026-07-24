class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        # s=set()
        # k=len(nums)
        # for i in range(k):
        #     for j in range(i,k):
        #         for x in range(j,k):
        #             s.add(nums[i]^nums[j]^nums[x])
        # return len(s)

        # k=len(nums)
        # ans=1
        # if k<=2:return k
        # while ans<k:
        #     ans<<=1
        # return ans

        f = lambda a,b:{*starmap(xor,product(a,b))}
        return len(f(a:={*nums},f(nums,nums)))
