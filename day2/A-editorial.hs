import Data.List (elemIndex)
import Data.Maybe (fromJust)

distance :: Int -> Int -> Int
--distance from to = 
--    if from >= to
--        then 6-from+to
--        else to-from
distance :: Int -> Int -> Int
distance from to
    | to > from = to - from
    | otherwise = 6 - from + to

--stoi :: Char -> Int
--stoi = fromJust . (`elemIndex` "roygbv")
colorIndex :: Char -> Int
colorIndex c =
    case elemindex c "roygbv" of
        Just i -> i
        Nothing -> error ("Unknown color: " ++ show c)

solve :: String -> Int
solve input = sum (zipWith distance (0 : indices) indices)  
    where
        indices = map stoi (concat (words input))
-- concat == takeWhile (/= '\n')

main :: IO ()
main = do
    input <- readFile "input.txt"
    print (solve input)
