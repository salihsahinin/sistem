---
title: "Cross products in the light of linear transformations | Chapter 11, Essence of linear algebra"
source: "https://www.youtube.com/watch?v=BaM7OCEm3G0&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=11"
author:
  - "[[3Blue1Brown]]"
published: 2016-09-01
created: 2026-11-17
description: "Why the formula for cross products matches the geometric intuition.Help fund future projects: https://www.patreon.com/3blue1brownAn equally valuable form of support is to simply share some of the vi"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=BaM7OCEm3G0)

Why the formula for cross products matches the geometric intuition.  
Help fund future projects: https://www.patreon.com/3blue1brown  
An equally valuable form of support is to simply share some of the videos.  
Home page: https://www.3blue1brown.com/  
  
For anyone who wants to understand the cross-product more deeply, this video shows how it relates to a certain linear transformation via duality. This perspective gives a very elegant explanation of why the traditional computation of a dot product corresponds to its geometric interpretation.  
  
Minor error at 1:44, the third line of the matrix should read "v1 \* w2 - w1 \* v2"  
  
\*Note, in all the computations here, I list the coordinates of the vectors as columns of a matrix, but many textbooks put them in the rows of a matrix instead. It makes no difference for the result since the determinant is unchanged after a transpose, but given how I've framed most of this series I think it is more intuitive to go with a column-centric approach.  
  
Full series: http://3b1b.co/eola  
  
Future series like this are funded by the community, through Patreon, where supporters get early access as the series is being produced.  
http://3b1b.co/support  
  
Thanks to these viewers for their contributions to translations  
Hebrew: Omer Tuchfeld  
Vietnamese: @ngvutuan2811  
  
\------------------  
  
3blue1brown is a channel about animating math, in all senses of the word animate. And you know the drill with YouTube, if you want to stay posted about new videos, subscribe, and click the bell to receive notifications (if you're into that).  
  
If you are new to this channel and want to see more, a good place to start is this playlist: https://goo.gl/WmnCQZ  
  
Various social media stuffs:  
Website: https://www.3blue1brown.com  
Twitter: https://twitter.com/3Blue1Brown  
Patreon: https://patreon.com/3blue1brown  
Facebook: https://www.facebook.com/3blue1brown  
Reddit: https://www.reddit.com/r/3Blue1Brown

## Transcript

### Introduction

**0:00** · \[Submit subtitle corrections at criblate.com\] Hey folks, where we left off I was talking about how to compute a three-dimensional cross product between two vectors, v cross w.

**0:25** · It's this funny thing where you write a matrix whose second column has the coordinates of v, whose third column has the coordinates of w, but the entries of that first column, weirdly, are the symbols i-hat, j-hat, and k-hat, where you just pretend like those guys are numbers for the sake of computations.

**0:43** · Then with that funky matrix in hand, you compute its determinant.

**0:48** · If you just chug along with those computations, ignoring the weirdness, you get some constant times i-hat, plus some constant times j-hat, plus some constant times k-hat.

**0:59** · How specifically you think about computing that determinant is kind of beside the point.

**1:04** · All that really matters here is that you'll end up with three different numbers that are interpreted as the coordinates of some resulting vector.

### Geometric properties

**1:13** · From here, students are typically told to just believe that the resulting vector has the following geometric properties.

**1:20** · Its length equals the area of the parallelogram defined by v and w.

**1:25** · It points in a direction perpendicular to both v and w, and this direction obeys the right-hand rule, in the sense that if you point your forefinger along v and your middle finger along w, then when you stick up your thumb, it'll point in the direction of the new vector.

**1:43** · There are some brute force computations that you could do to confirm these facts, but I want to share with you a really elegant line of reasoning.

**1:51** · It leverages a bit of background, though, so for this video I'm assuming that everybody has watched chapter 5 on the determinant and chapter 7, where I introduced the idea of duality.

### Duality

**2:04** · As a quick reminder, the idea of duality is that any time you have a linear transformation from some space to the number line, it's associated with a unique vector in that space, in the sense that performing the linear transformation is the same as taking a dot product with that vector.

**2:22** · Numerically, this is because one of those transformations is described by a matrix with just one row, where each column tells you the number that each basis vector lands on.

**2:35** · And multiplying this matrix by some vector v is computationally identical to taking the dot product between v and the vector you get by turning that matrix on its side.

**2:46** · The takeaway is that whenever you're out in the mathematical wild and you find a linear transformation to the number line, you will be able to match it to some vector, which is called the dual vector of that transformation, so that performing the linear transformation is the same as taking a dot product with that vector.

### Crossproduct

**3:06** · The cross product gives us a really slick example of this process in action.

**3:10** · It takes some effort, but it's definitely worth it.

**3:13** · What I'm going to do is define a certain linear transformation from three dimensions to the number line, and it'll be defined in terms of the two vectors v and w.

**3:23** · Then when we associate that transformation with its dual vector in 3D space, that dual vector is going to be the cross product of v and w.

**3:33** · The reason for doing this will be that understanding that transformation is going to make clear the connection between the computation and the geometry of the cross product.

**3:44** · So to back up a bit, remember in two dimensions what it meant to compute the 2D version of the cross product?

### Crossproduct 2D

**3:50** · When you have two vectors v and w, you put the coordinates of v as the first column of a matrix and the coordinates of w as the second column of a matrix.

**3:59** · Then you just compute the determinant.

**4:01** · There's no nonsense with basis vectors stuck in a matrix or anything like that, just an ordinary determinant returning a number.

**4:09** · Geometrically, this gives us the area of a parallelogram spanned out by those two vectors, with the possibility of being negative depending on the orientation of the vectors.

**4:19** · Now, if you didn't already know the 3D cross product and you're trying to extrapolate, you might imagine that it involves taking three separate 3D vectors, u, v, and w, and making their coordinates the columns of a 3x3 matrix, then computing the determinant of that matrix.

**4:38** · And as you know from chapter 5, geometrically this would give you the volume of a parallelepiped spanned out by those three vectors, with a plus or minus sign depending on the right hand rule orientation of those three vectors.

**4:53** · Of course, you all know that this is not the 3D cross product.

**4:56** · The actual 3D cross product takes in two vectors and spits out a vector.

### Crossproduct 3D

**5:02** · It doesn't take in three vectors and spit out a number.

**5:05** · But this idea actually gets us really close to what the real cross product is.

**5:10** · Consider that first vector u to be a variable, say with variable entries x, y, and z, while v and w remain fixed.

**5:22** · What we have then is a function from three dimensions to the number line.

**5:27** · You input some vector (x, y, z) and you get out a number by taking the determinant of a matrix whose first column is (x, y, z) and whose other two columns are the coordinates of the constant vectors v and w.

**5:40** · Geometrically, the meaning of this function is that for any input vector x, y, z, you consider the parallelepiped defined by this vector, v and w.

**5:51** · Then you return its volume with a plus or minus sign depending on orientation.

**5:57** · Now, this might feel like kind of a random thing to do.

**6:00** · I mean, where does this function come from?

**6:01** · Why are we defining it this way?

**6:03** · And I'll admit, at this stage it might kind of feel like it's coming out of the blue.

**6:06** · But if you're willing to go along with it and play around with the properties that this guy has, it's the key to understanding the cross product.

**6:15** · One really important fact about this function is that it's linear.

**6:20** · I'll actually leave it to you to work through the details of why this is true based on properties of the determinant.

**6:26** · But once you know that it's linear, we can start bringing in the idea of duality.

### Matrix multiplication

**6:35** · Once you know that it's linear, you know that there's some way to describe this function as matrix multiplication.

**6:41** · Specifically, since it's a function that goes from three dimensions to one dimension, there will be a one by three matrix that encodes this transformation.

**6:53** · And the whole idea of duality is that the special thing about transformations from several dimensions to one dimension is that you can turn that matrix on its side and instead interpret the entire transformation as the dot product with a certain vector.

**7:07** · What we're looking for is the special 3D vector that I'll call p such that taking the dot product between p and any other vector (x, y, z) gives the same result as plugging in x, y, z as the first column of a three by three matrix whose other two columns have the coordinates of v and w, then computing the determinant.

### Computing the determinant

**7:29** · I'll get to the geometry of this in just a moment, but right now let's dig in and think about what this means computationally.

**7:35** · Taking the dot product between p and (x, y, z) will give us something times x plus something times y plus something times z, where those "somethings" are the coordinates of p.

**7:47** · But on the right side here, when you compute the determinant, you can organize it to look like some constant times x plus some constant times y plus some constant times z, where those constants involve certain combinations of the components of v and w.

**8:03** · So those constants, those particular combinations of the coordinates of v and w are going to be the coordinates of the vector p that we're looking for.

**8:18** · But what's going on on the right here should feel very familiar to anyone who's actually worked through a cross product computation.

**8:25** · Collecting the constant terms that are multiplied by x, y, and by z like this is no different from plugging in the symbols i-hat, j-hat, and k-hat to that first column, and seeing which coefficients aggregate on each one of those terms.

**8:40** · It's just that plugging in i-hat, j-hat, and k-hat is a way of signaling that we should interpret those coefficients as the coordinates of a vector.

**8:51** · So what all of this is saying is that this funky computation can be thought of as a way to answer the following question.

**8:57** · What vector p has the special property that when you take a dot product between p and some vector (x, y, z), it gives the same result as plugging in (x, y, z) to the first column of a matrix whose other two columns have the coordinates of v and w, then computing the determinant.

### Geometric interpretation

**9:15** · That's a bit of a mouthful, but it's an important question to digest for this video.

**9:21** · Now for the cool part, which ties all this together with the geometric understanding of the cross product that I introduced last video.

**9:28** · I'm going to ask the same question again, but this time we're going to try to answer it geometrically instead of computationally.

**9:36** · What 3D vector p has the special property that when you take a dot product between p and some other vector (x, y, z), it gives the same result as if you took the signed volume of a parallelepiped defined by this vector (x, y, z) along with v and w.

**9:57** · Remember, the geometric interpretation of a dot product between a vector p and some other vector is to project that other vector onto p, then to multiply the length of that projection by the length of p.

**10:13** · With that in mind, let me show a certain way to think about the volume of the parallelepiped that we care about.

**10:20** · Start by taking the area of the parallelogram defined by v and w, then multiply it not by the length of (x, y, z), but by the component of (x, y, z) that's perpendicular to that parallelogram.

**10:34** · In other words, the way our linear function works on a given vector is to project that vector onto a line that's perpendicular to both v and w, then to multiply the length of that projection by the area of the parallelogram spanned by v and w.

**10:51** · But this is the same thing as taking a dot product between (x, y, z) and a vector that's perpendicular to v and w with a length equal to the area of that parallelogram.

**11:03** · What's more, if you choose the appropriate direction for that vector, the cases where the dot product is negative will line up with the cases where the right hand rule for the orientation of x, y, z, v and w is negative.

### Summary

**11:19** · This means that we just found a vector p so that taking a dot product between p and some vector (x, y, z) is the same thing as computing that determinant of a 3x3 matrix whose columns are (x, y, z), the coordinates of v and w.

**11:35** · So the answer that we found earlier computationally using that special notational trick must correspond geometrically to this vector.

**11:43** · This is the fundamental reason why the computation and the geometric interpretation of the cross product are related.

### Dual vectors

**11:52** · Just to sum up what happened here, I started by defining a linear transformation from 3D space to the number line, and it was defined in terms of the vectors v and w.

**12:03** · Then I went through two separate ways to think about the dual vector of this transformation, the vector such that applying the transformation is the same thing as taking a dot product with that vector.

**12:14** · On the one hand, a computational approach will lead you to the trick of plugging in the symbols i-hat, j-hat, and k-hat to the first column of a matrix and computing the determinant.

**12:26** · But thinking geometrically, we can deduce that this dual vector must be perpendicular to v and w with a length equal to the area of the parallelogram spanned out by those two vectors.

**12:39** · Since both of these approaches give us a dual vector to the same transformation, they must be the same vector.

### Outro

**12:47** · So that wraps up dot products and cross products, and the next video will be a really important concept for linear algebra, change of basis.