console.log("\n-------- makeCounter() -----------")
function makeCounter() {
    let count = 1

    return function () {
        return count++
    }
}
let counter = makeCounter()
console.log(counter())
console.log(counter())
console.log(counter())

console.log("\n-------- once(fn) -----------")
function once(fn) {
    let cached = fn
    return function () {
        return cached
    }
}
let func = once(counter())
console.log(func())
console.log(func())

console.log("\n-------- memoize() -----------")
function fibonacci(n) {
    if (n <= 1) return n;
    return fibonacci(n - 1) + fibonacci(n - 2);
}


console.log("\n-------- 4 -----------")
for (var i = 0; i < 3; i++) setTimeout(() => console.log(i), 0);

