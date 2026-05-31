class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        let hash = {}
        for (let str of strs) {
            let key = Array(26).fill(0)
            for (let char of str) {
                key[char.charCodeAt() - 'a'.charCodeAt()] += 1
            }
            key.join('')
            if (!hash[key])
                hash[key] = []
            hash[key].push(str)
        }
        return Object.values(hash)
    }
}
