ThisBuild / scalaVersion := "2.12.18"

ThisBuild / version := "1.0.0"

ThisBuild / name := "FundScope"

libraryDependencies ++= Seq(
  "org.apache.spark" %% "spark-sql" % "3.5.4"
)
