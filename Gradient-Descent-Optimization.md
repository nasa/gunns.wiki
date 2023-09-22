**NOTE this page is in work...**

[Gradient Descent Optimization (GDO)](https://en.wikipedia.org/wiki/Gradient_descent) is a good method for improving a single parameter, once your estimate is close to the truth.  Although our implementation supports multi-variate tuning, in practice we find it doesn't perform reliably for more than one variable, so we recommend just using this to tune a single variable.  Also, GDO only converges to the minimum within the local trough that you start in, so it isn't good at finding the global minimum unless you start it in the same trough as the global minimum.

