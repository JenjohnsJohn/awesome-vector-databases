# Awesome Vector databases

Build an exact baseline before tuning approximate search.

## Decision

Rank a small reference set by squared Euclidean distance. Compare returned IDs with approximate top-k results using the same filter and metric. Count the overlap divided by the size of the reference set. Normalizing vectors changes how magnitude affects ranking, so document preprocessing before comparing runs.

## Reading path

1. [Review distance conventions](https://github.com/facebookresearch/faiss/wiki/MetricType-and-distances)
2. [Compare exact and indexed plans](https://github.com/pgvector/pgvector)
3. [Configure a search request](https://qdrant.tech/documentation/concepts/search/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def nearest(points, query, k):
    if k < 1:
        raise ValueError("positive k required")
    x, y = query
    scores = [((a-x)**2 + (b-y)**2, key) for key, (a, b) in points.items()]
    return [key for _, key in sorted(scores)[:k]]

assert nearest({2:(1,0),1:(0,1)},(0,0),1) == [1]
assert nearest({1:(1,1),2:(4,4)},(3,4),2) == [2,1]
assert nearest({},(1,1),2) == []
```

## Limitations

Linear scan over finite two-dimensional coordinates with numeric IDs. Test recall and latency separately on a representative collection. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
