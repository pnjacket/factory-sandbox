# Names

The functions in `greet.py` use the name that they are given as it is. They do not check it and do not change it: no trimming, no case change, no check for an empty value.

For example:

```python
>>> from greet import greet
>>> greet("  ada ")
'Hi there,   ada !!'
```

The spaces and the lower case of the name come back unchanged.

An empty name is used as it is, too.
