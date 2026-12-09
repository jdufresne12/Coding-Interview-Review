// 2665. Counter 2
type Counter = {
    increment: () => number,
    decrement: () => number,
    reset: () => number,
    printVal: () => void
}

function createCounter(init: number): Counter {
    let currentVal = init

    const increment = (): number => {
        return ++currentVal
    }
    const decrement = (): number => {
        return --currentVal
    }
    const reset = (): number => {
        return currentVal = init
    }

    const printVal = (): void => console.log(currentVal)

    return {
        increment,
        decrement,
        reset,
        printVal
    }
};


const counter = createCounter(5)
counter.printVal();
counter.increment(); // 6
counter.printVal();
counter.reset(); // 5
counter.printVal();
counter.decrement(); // 4
counter.printVal();