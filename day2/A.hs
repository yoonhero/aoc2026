import Data.List (elemIndex)
import Data.Maybe (fromJust)

distance :: Int -> Int -> Int
distance from to = 
    if from >= to
        then 6-from+to
        else to-from

stoi :: Char -> Int
stoi = fromJust . (`elemIndex` "roygbv")

solve :: String -> Int
solve input = sum (zipWith distance (0 : indices) indices)  
    where
        indices = map stoi (concat (words input))

main :: IO ()
main = do
    input <- readFile "input.txt"
    print (solve input)
