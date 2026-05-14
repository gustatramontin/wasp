import Control.Monad (replicateM_)
import Data.List (intercalate)

getList :: (Read a) => IO [a]
getList = do
  line <- getLine
  let values = map read $ words line
  return values

getNumber :: (Read a) => IO a
getNumber = do
  line <- getLine
  let value = read line
  return value

main :: IO ()
main = do
  putStrLn "Hello World"
