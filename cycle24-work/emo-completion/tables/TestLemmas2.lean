#check @List.mergeSort
#check @List.Perm.count_eq
#check @List.mergeSort_perm
#check @List.Pairwise.imp
#check @List.Nodup
example : [3,1,2].mergeSort (· ≤ ·) = [1,2,3] := by decide
