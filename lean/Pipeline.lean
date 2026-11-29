-- Root module of the standalone Lean project for this result.
-- It imports the files of both parts of the paper:
--   Pipeline/Ozawa/   question (5)(i)  (Main.lean imports Rational, Scalar, Spectral, Witness)
--   Pipeline/Ozawa2/  question (5)(ii) (Main.lean imports Standard, Readings, Channels,
--                     Depolarizing, Spectral, Witness)
-- Each Main.lean ends with the `#print axioms` lines that scripts/lean_check.sh checks.
-- The files under Pipeline/Ozawa/ and Pipeline/Ozawa2/ are byte-identical copies of the files
-- of the pipeline repository's lean/ project at commit e92a1fd (2026-11-29).
import Pipeline.Ozawa.Main
import Pipeline.Ozawa2.Main
