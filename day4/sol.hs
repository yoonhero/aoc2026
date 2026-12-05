-- fucking slow code!!
-- today's tip - do not use indexing&length in Haskell!
-- loop :: String -> String -> Int -> Maybe String
-- loop s t (-1) = Just t
-- loop s t i
--   | s !! i == t !! i || s !! i == "?" = loop s t (i-1)
--   | t == "?" = loop s t' (i-1)
--   | otherwise = Nothing
--   where
--     t' = take i t ++ [s !! i] ++ drop (i+1) t
loop :: String -> String -> Maybe String
loop [] t = Just t
loop s [] = Just s
loop (x:xs) (y:ys)
  | x == y || x == '?' = (y :) <$> loop xs ys
  | y == '?'           = (x :) <$> loop xs ys
  | otherwise          = Nothing
-- The Beauty of Recursion!

check :: String -> String -> Int -> Bool
check [] _ _ = True
check code pat d =
  case loop (take d code) pat of
    Just p -> check (drop d code) p d
    Nothing -> False


solve :: String -> Int -> Int
solve code d
  | check code (take d code) d = d
  | otherwise = solve code (d+1)

main :: IO ()
main = do
  input <- readFile "input.txt"
  let code = concat (lines input)
  print (solve code 1)
