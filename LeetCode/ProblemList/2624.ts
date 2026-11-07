// 2624. Snail Traversal
interface Array<T> {
    snail(rowsCount: number, colsCount: number): number[][];
}


Array.prototype.snail = function (rowsCount: number, colsCount: number): number[][] {
    if (rowsCount * colsCount !== this.length) return []
    let idx = 0

    let snail: number[][] = Array(rowsCount).fill(null).map(() => Array(colsCount).fill(0))

    function isEven(num: number): boolean { return num % 2 === 0 }
    for (let i = 0; i < colsCount; i++) {
        let j = isEven(i) ? 0 : rowsCount - 1
        while (j >= 0 && j < rowsCount) {
            snail[j][i] = this[idx]
            idx++;
            isEven(i) ? j++ : j--
        }
    }
    return snail
}

function printArray(arr: number[][]) {
    for (const i in arr) {
        console.log(i)
        console.log("\n")
    }
}


const arr = [1, 2, 3, 4];
console.log(arr.snail(1, 4)) // [[1,2,3,4]]