def nearest(points, query, k):
    if k < 1:
        raise ValueError("positive k required")
    x, y = query
    scores = [((a-x)**2 + (b-y)**2, key) for key, (a, b) in points.items()]
    return [key for _, key in sorted(scores)[:k]]


if __name__ == "__main__":
    assert nearest({2:(1,0),1:(0,1)},(0,0),1) == [1]
    assert nearest({1:(1,1),2:(4,4)},(3,4),2) == [2,1]
    assert nearest({},(1,1),2) == []
    print("All examples passed")
