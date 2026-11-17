---
title: "Cramer's rule, explained geometrically | Chapter 12, Essence of linear algebra"
source: "https://www.youtube.com/watch?v=jBsC34PxzoM&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=12"
author:
  - "[[3Blue1Brown]]"
published: 2019-03-17
created: 2026-11-17
description: "This rule seems random to many students, but it has a beautiful reason for being true.Help fund future projects: https://www.patreon.com/3blue1brownAn equally valuable form of support is to simply s"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=jBsC34PxzoM)

This rule seems random to many students, but it has a beautiful reason for being true.  
Help fund future projects: https://www.patreon.com/3blue1brown  
An equally valuable form of support is to simply share some of the videos.  
Home page: https://www.3blue1brown.com/  
  
Thanks to these viewers for their contributions to translations  
Hebrew: Omer Tuchfeld  
  
\----  
  
If you want to contribute translated subtitles or to help review those that have already been made by others and need approval, you can click the gear icon in the video and go to subtitles/cc, then "add subtitles/cc". I really appreciate those who do this, as it helps make the lessons accessible to more people.  
  
Music by Vincent Rubinetti.  
Download the music on Bandcamp:  
https://vincerubinetti.bandcamp.com/album/the-music-of-3blue1brown  
  
Stream the music on Spotify:  
https://open.spotify.com/album/1dVyjwS8FBqXhRunaG5W5u  
  
\------------------  
  
3blue1brown is a channel about animating math, in all senses of the word animate. And you know the drill with YouTube, if you want to stay posted on new videos, subscribe: http://3b1b.co/subscribe  
  
Various social media stuffs:  
Website: https://www.3blue1brown.com  
Twitter: https://twitter.com/3blue1brown  
Reddit: https://www.reddit.com/r/3blue1brown  
Instagram: https://www.instagram.com/3blue1brown\_animations/  
Patreon: https://patreon.com/3blue1brown  
Facebook: https://www.facebook.com/3blue1brown

## Transcript

### Introduction to Cramer's rule

**0:00** · \[Submit subtitle corrections at criblate.com\] In a previous video I've talked about linear systems of equations, and I sort of brushed aside the discussion of actually computing solutions to these systems.

**0:19** · And while it's true that number crunching is typically something we leave to the computers, digging into some of these computational methods is a good litmus test for whether or not you actually understand what's going on, since that's really where the rubber meets the road.

**0:32** · Here I want to describe the geometry behind a certain method for computing solutions to these systems, known as Cramer's rule.

**0:39** · The relevant background here is understanding determinants, a little bit of dot products, and of course linear systems of equations, so be sure to watch the relevant videos on those topics if you're unfamiliar or rusty.

**0:51** · But first I should say up front that this Cramer's rule is not actually the best way for computing solutions to linear systems of equations, Gaussian elimination for example will always be faster.

**1:01** · So why learn it?

**1:03** · Well think of it as a sort of cultural excursion.

**1:06** · It's a helpful exercise in deepening your knowledge of the theory behind these systems.

**1:11** · Wrapping your mind around this concept is going to help consolidate ideas from linear algebra, like the determinant and linear systems, by seeing how they relate to each other.

**1:20** · Also from a purely artistic standpoint the ultimate result here is just really pretty to think about, way more so than Gaussian elimination.

### Geometric view of linear systems

**1:28** · Alright so the setup here will be some linear system of equations, say with two unknowns x and y and two equations.

**1:36** · In principle everything we're talking about will also work for systems with larger number of unknowns and the same number of equations, but for simplicity a smaller example is just nicer to hold in our heads.

**1:46** · So as I talked about in a previous video you can think of this setup geometrically as a certain known matrix transforming an unknown vector (x, y) where you know what the output is going to be, in this case (-4, -2).

**2:00** · Remember the columns of this matrix are telling you how that matrix acts as a transform, each one telling you where the basis vectors of the input space land.

**2:10** · So what we have is a sort of puzzle, which input vector (x, y) is going to land on this output (-4, -2).

**2:19** · One way to think about our little puzzle here is that we know the given output vector is some linear combination of the columns of the matrix x times the vector where i-hat lands plus y times the vector where j-hat lands, but what we want is to figure out what exactly that linear combination should be.

**2:37** · Remember the type of answer you get here can depend on whether or not the transformation squishes all of space into a lower dimension, that is if it has a zero determinant.

**2:46** · In that case either none of the inputs land on our given output, or there's a whole bunch of inputs landing on that output.

**2:57** · But for this video we'll limit our view to the case of a non-zero determinant, meaning the outputs of this transformation still span the full n-dimensional space that it started in.

**3:07** · Every input lands on one and only one output, and every output has one and only one input.

**3:14** · As a first pass let me show you an idea that's wrong but in the right direction.

### Using dot products

**3:18** · The x coordinate of this mystery input vector is what you get by taking its dot product with the first basis vector (1, 0).

**3:26** · Likewise the y coordinate is what you get by dotting it with the second basis vector, (0, 1).

**3:31** · So maybe you hope that after the transformation the dot products with the transformed version of the mystery vector with the transformed version of the basis vectors will also be these coordinates x and y.

**3:43** · That'd be fantastic because we know what the transformed version of each of those vectors are.

**3:51** · There's just one problem with it, it's not at all true.

**3:54** · For most linear transformations the dot product before and after the transformation will look very different.

**4:00** · For example, you could have two vectors generally pointing in the same direction with a positive dot product, which get pulled apart from each other during the transformation in such a way that they end up having a negative dot product.

**4:12** · Likewise things that start off perpendicular with dot product 0, like the two basis vectors, quite often don't stay perpendicular to each other after the transformation, that is they don't preserve that 0 dot product.

**4:24** · And looking at the example I just showed dot products certainly aren't preserved, they tend to get bigger since most vectors are getting stretched out.

**4:31** · In fact, worthwhile side note here, transformations which do preserve dot products are special enough to have their own name, orthonormal transformations.

**4:39** · These are the ones that leave all of the basis vectors perpendicular to each other and still with unit lengths.

**4:45** · You often think of these as the rotation matrices, they correspond to rigid motion with no stretching or squishing or morphing.

**4:53** · Solving a linear system with an orthonormal matrix is actually super easy.

**4:57** · Because dot products are preserved, taking the dot product between the output vector and all the columns of your matrix will be the same as taking the dot product between the mystery input vector and all of the basis vectors, which is the same as just finding the coordinates of that mystery input.

**5:13** · So in that very special case, x would be the dot product of the first column with the output vector, and y would be the dot product of the second column with the output vector.

### Coordinates as areas and volumes

**5:26** · Why am I bringing this up when this idea breaks down for almost all linear systems?

**5:31** · Well, it points us in a direction of something to look for.

**5:34** · Is there an alternate geometric understanding for the coordinates of our input vector that remains unchanged after the transformation?

**5:42** · If your mind has been mulling over determinants, you might think of the following clever idea.

**5:47** · Take the parallelogram defined by the first basis vector i-hat and the mystery input vector xy.

**5:54** · The area of this parallelogram is the base, 1, times the height perpendicular to that base, which is the y-coordinate of that input vector.

**6:03** · So the area of that parallelogram is a sort of screwy roundabout way to describe the vector's y-coordinate.

**6:10** · It's a wacky way to talk about coordinates, but run with me.

**6:13** · And actually, to be a little more accurate, you should think of this as the signed area of that parallelogram, in the sense described in the determinant video.

**6:22** · That way, a vector with a negative y-coordinate would correspond to a negative area for this parallelogram, at least if you think of i-hat as in some sense being the first out of these two vectors defining the parallelogram.

**6:35** · And symmetrically, if you look at the parallelogram spanned by our mystery input vector and the second basis, j-hat, its area is going to be the x-coordinate of that mystery vector.

**6:45** · Again, it's a strange way to represent the x-coordinate, but see what it buys us in a moment.

**6:50** · And just to make sure it's clear how this might generalize, let's look in three dimensions.

**6:54** · Ordinarily, the way you might think about one of a vector's coordinates, say its z-coordinate, would be to take its dot product with the third standard basis vector, often called k-hat.

**7:04** · But an alternate geometric interpretation would be to consider the parallelepiped that it creates with the other two basis vectors, i-hat and j-hat.

**7:13** · If you think of the square with area 1 spanned by i-hat and j-hat as the base of this whole shape, then its volume is the same as its height, which is the third coordinate of our vector.

**7:24** · And likewise, the wacky way to think about the other coordinates of the vector would be to form a parallelepiped using the vector and then all of the basis vectors other than the one corresponding to the direction you're looking for.

**7:35** · Then the volume of this gives you the coordinate.

**7:38** · Or rather, we should be talking about the signed volume of parallelepiped in the sense described in the determinant video using the right-hand rule.

**7:45** · So the order in which you list these three vectors matters.

**7:48** · That way, negative coordinates still make sense.

**7:52** · Okay, so why think of coordinates as areas and volumes like this?

### The geometry of Cramer's rule

**7:55** · Well, as you apply some sort of matrix transformation, the areas of these parallelograms, well, they don't stay the same, they might get scaled up or down.

**8:04** · But, and this is the key idea of determinants, all of the areas get scaled by the same amount, namely the determinant of our transformation matrix.

**8:13** · For example, if you look at the parallelogram spanned by the vector where your first basis vector lands, which is the first column of the matrix, and the transformed version of (x, y), what is its area?

**8:25** · Well, this is the transformed version of the parallelogram we were looking at earlier, the one whose area was the y-coordinate of the mystery input vector.

**8:33** · So its area is just going to be the determinant of the transformation multiplied by that y-coordinate.

**8:40** · So that means we can solve for y by taking the area of this new parallelogram in the output space divided by the determinant of the full transformation.

**8:50** · And how do you get that area?

**8:53** · Well, we know the coordinates for where the mystery input vector lands, that's the whole point of a linear system of equations.

**8:59** · So what you might do is create a new matrix whose first column is the same as that of our matrix, but whose second column is the output vector, and then you take its determinant.

**9:11** · So look at that, just using data from the output of the transformation, namely the columns of the matrix and the coordinates of our output vector, we can recover the y-coordinate of the mystery input vector, which is halfway to solving the system.

**9:25** · Likewise, the same idea can give us the x-coordinate.

**9:28** · Look at the parallelogram we defined earlier, which encodes the x-coordinate of the mystery input vector spanned by that vector and j-hat.

**9:36** · The transformed version of this guy is spanned by the output vector and the second column of the matrix, and its area will have been multiplied by the determinant of that matrix.

**9:47** · So to solve for x, you can take this new area divided by the determinant of the full transformation.

**9:53** · And similar to what we did before, you can compute the area of that output parallelogram by creating a new matrix whose first column is the output vector and whose second column is the same as the original matrix.

**10:06** · So again, just using data from the output space, the numbers we see in our original linear system, we can solve for what x must be.

**10:13** · This formula for finding the solutions to a linear system of equations is known as Cramer's rule.

### Sanity check and generalization

**10:19** · Here, just to sanity check ourselves, plug in some numbers here.

**10:22** · The determinant of that top altered matrix is 4 plus 2, which is 6, and the bottom determinant is 2, so the x-coordinate should be 3.

**10:31** · And indeed, looking back at the input vector we started with, the x-coordinate is 3.

**10:36** · Likewise, Cramer's rule suggests that the y-coordinate should be 4 divided by 2, or 2, and that is in fact the y-coordinate of the input vector we were starting with.

**10:47** · The case with three dimensions or more is similar, and I highly recommend you take a moment to pause and think through it yourself.

**10:54** · Here, I'll give you a little bit of momentum.

**10:56** · What we have is a known transformation given by some 3x3 matrix and a known output vector given by the right side of our linear system, and we want to know what input lands on that output.

**11:09** · And if you think of, say, the z-coordinate of that input vector as the volume of that special parallelepiped we were looking at earlier, spanned by i-hat, j-hat, and the mystery input vector, what happens to that volume after the transformation?

**11:24** · And what are the various ways you can compute that volume?

**11:28** · Really, pause and take a moment to think through the details of generalizing this to higher dimensions, finding an expression for each coordinate of the solution to a larger linear system.

**11:38** · Thinking through more general cases like this and convincing yourself that it works and why it works is where all the learning really happens, much more so than listening to some dude on YouTube walk you through the same reasoning again.