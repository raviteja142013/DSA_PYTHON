Using a second pointer enables comparision thus helps in making decisions accordingly. It can thus be used to reduce time complexity by avoiding nested loops in case of comparison tasks
Two pointer strategies: 
    Inward traversal -> pointers start from opposite ends and travel toward center, until a condition is met or they meet/cross each other
    Unidirectional traversal -> Both pointers start at the same end. Both solve different supplementary purposes. Common application is when we want one pointer to find information (usually right pointer) and other to keep track of information (usually left pointer)
    Staged traversal -> we traverse with one pointer, and when it lands on teh element taht meets a certain condition, we travers the second pointer. First pointer is used for searching for something, and once found, a second pointer finds additional information concerning the value at the first pointer

Flags hinting for the use of two pointers:
    ->Problems with predictable dynamics (sorted pattern, symmetrical pattern etc)
    ->Problems wanting a pair of values as output

Real world example: 
    Garbage collection algorithms which work with a 'scan' pointer and a 'free' pointer

Problems:
    Inward Traversal:
        PairSumSorted
        TripletSum
        LargestContainer
        IsPalindromeValid
    Unidirectional Traversal:
        Shift zeroes to end (PDF 2)
    Staged Traversal:
        Next Lexicographical sequence (PDF 2)
