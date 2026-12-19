nums = [1, 0, -1, 0, -2, 2]
target = 0

result = []

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        for k in range(j + 1, len(nums)):
            for l in range(k + 1, len(nums)):

                if nums[i] + nums[j] + nums[k] + nums[l] == target:
                    combination = sorted([nums[i], nums[j], nums[k], nums[l]])

                    if combination not in result:
                        result.append(combination)
print(result)